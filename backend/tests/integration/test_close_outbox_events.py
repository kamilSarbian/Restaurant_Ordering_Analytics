"""PostgreSQL tests for recording Close outbox events with payment success."""

from __future__ import annotations

import json
import logging
from collections.abc import Generator
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.close_outbox import events as close_events
from app.close_outbox.config import CloseIntegrationConfig
from app.close_outbox.dispatcher import CloseHttpResponse
from app.close_outbox.events import record_payment_succeeded
from app.close_outbox.models import CloseOutboxStatus
from app.core.config import Settings
from app.core.rate_limit import FixedWindowRateLimiter
from app.database.session import create_session_factory
from app.main import create_app
from app.orders.models import Order
from app.orders.origins import OrderDataOrigin
from app.payments import demo_checkout
from app.payments.models import Payment
from app.payments.providers import PaymentProvider
from app.payments.statuses import PaymentStatus
from app.payments.stripe_checkout import build_stripe_idempotency_key
from app.payments.stripe_webhook import (
    StripeWebhookEventType,
    VerifiedStripeCheckoutEvent,
)
from app.payments.webhook import process_verified_stripe_event
from tests.integration.close_outbox_support import (
    CLOSE_SECRET,
    LINE_SPECS,
    ORDER_TOTAL,
    SUCCEEDED_DEMO_PAYMENT_ID,
    clear_outbox_and_orders,
    enabled_integration,
    outbox_rows,
    store_order_with_lines,
)

pytestmark = pytest.mark.integration

CHECKOUT_PATH = "/api/v1/orders/{public_order_number}/checkout-session"
WEBHOOK_PATH = "/api/v1/stripe/webhook"
NOW = datetime(2026, 12, 21, 10, 15, 30, 123456, tzinfo=UTC)
STRIPE_CREATED_AT = datetime(2026, 12, 21, 10, 16, tzinfo=UTC)
FAILED_DEMO_PAYMENT_ID = UUID("00000000-0000-4000-8000-000000000095")


class _RecordingTransport:
    """Accept every Close request without network access."""

    def __init__(self) -> None:
        self.bodies: list[bytes] = []

    def post(
        self,
        url: str,
        *,
        body: bytes,
        headers: dict[str, str],
        timeout_seconds: float,
    ) -> CloseHttpResponse:
        """Record the body and acknowledge it as recorded."""
        self.bodies.append(body)
        return CloseHttpResponse(status=201, body=b'{"status":"recorded"}')


class _StaticVerifier:
    """Return one predetermined verified Stripe event."""

    def __init__(self, verified_event: VerifiedStripeCheckoutEvent) -> None:
        self.verified_event = verified_event

    def verify(
        self, payload: bytes, signature_header: str
    ) -> VerifiedStripeCheckoutEvent:
        """Return the configured event without provider access."""
        return self.verified_event


@pytest.fixture(autouse=True)
def empty_tables(test_database_engine: Engine) -> Generator[None, None, None]:
    """Isolate every case from other outbox, order and menu rows."""
    clear_outbox_and_orders(test_database_engine)
    try:
        yield
    finally:
        clear_outbox_and_orders(test_database_engine)


@pytest.fixture(autouse=True)
def enabled_outbox_logger(monkeypatch: pytest.MonkeyPatch) -> None:
    """Re-enable the module logger that Alembic's fileConfig disables."""
    monkeypatch.setattr(close_events.LOGGER, "disabled", False)


@pytest.fixture
def session_factory(test_database_engine: Engine) -> sessionmaker[Session]:
    """Provide sessions bound to the isolated PostgreSQL database."""
    return create_session_factory(test_database_engine)


def _demo_checkout(
    session_factory: sessionmaker[Session],
    public_number: str,
    token: str,
    *,
    close_integration: CloseIntegrationConfig | None,
    payment_id: UUID = SUCCEEDED_DEMO_PAYMENT_ID,
):
    with session_factory() as session:
        return demo_checkout.checkout_demo_order(
            session,
            public_order_number=public_number,
            access_token=token,
            request_idempotency_key=uuid4(),
            payment_provider=PaymentProvider.DEMO.value,
            now_provider=lambda: NOW,
            payment_id_provider=lambda: payment_id,
            close_integration=close_integration,
        )


def _store_pending_stripe_payment(
    session_factory: sessionmaker[Session],
    order_id: UUID,
    *,
    currency: str = "NOK",
) -> Payment:
    payment_id = uuid4()
    payment = Payment(
        id=payment_id,
        order_id=order_id,
        status=PaymentStatus.PENDING.value,
        amount=ORDER_TOTAL,
        currency=currency,
        request_idempotency_key=uuid4(),
        provider=PaymentProvider.STRIPE_TEST.value,
        provider_idempotency_key=build_stripe_idempotency_key(payment_id),
        provider_session_id=f"cs_synthetic_{payment_id.hex}",
        provider_checkout_url="https://checkout.example.test/synthetic",
        provider_checkout_expires_at=NOW + timedelta(hours=1),
        succeeded_at=None,
    )
    with session_factory.begin() as session:
        session.add(payment)
        session.flush()
        session.expunge(payment)
    return payment


def _completed_event(
    session_factory: sessionmaker[Session],
    order_id: UUID,
    payment: Payment,
) -> VerifiedStripeCheckoutEvent:
    with session_factory() as session:
        order = session.get(Order, order_id)
        assert order is not None
        public_number = order.public_order_number
    return VerifiedStripeCheckoutEvent(
        stripe_event_id=f"evt_synthetic_{uuid4().hex}",
        event_type=StripeWebhookEventType.COMPLETED,
        livemode=False,
        stripe_created_at=STRIPE_CREATED_AT,
        stripe_checkout_session_id=str(payment.provider_session_id),
        session_status="complete",
        payment_status="paid",
        mode="payment",
        amount_total=payment.amount,
        currency=payment.currency.lower(),
        metadata_payment_id=str(payment.id),
        metadata_order_id=str(order_id),
        metadata_public_order_number=public_number,
    )


def _assert_contract_body(
    body: str,
    *,
    event_id: UUID,
    public_number: str,
    payment_id: UUID,
    provider: str,
    succeeded_at: datetime,
) -> None:
    document = json.loads(body)
    assert list(document) == [
        "event_id",
        "event_type",
        "occurred_at",
        "order",
        "payment",
    ]
    assert document["event_id"] == str(event_id)
    assert document["event_type"] == "payment.succeeded"
    assert document["occurred_at"] == succeeded_at.isoformat()
    assert datetime.fromisoformat(document["occurred_at"]).utcoffset() is not None
    order = document["order"]
    assert list(order) == [
        "public_order_number",
        "order_type",
        "currency",
        "total_amount",
        "lines",
    ]
    assert order["public_order_number"] == public_number
    assert order["order_type"] == "takeaway"
    assert order["currency"] == "NOK"
    assert type(order["total_amount"]) is int
    assert order["total_amount"] == ORDER_TOTAL
    assert order["lines"] == [
        {
            "position": position,
            "category": category,
            "name": name,
            "quantity": quantity,
            "unit_price_amount": price,
            "line_total_amount": quantity * price,
        }
        for position, category, name, quantity, price in LINE_SPECS
    ]
    for line in order["lines"]:
        assert list(line) == [
            "position",
            "category",
            "name",
            "quantity",
            "unit_price_amount",
            "line_total_amount",
        ]
        assert all(
            type(line[key]) is int
            for key in (
                "position",
                "quantity",
                "unit_price_amount",
                "line_total_amount",
            )
        )
        assert all(type(line[key]) is str for key in ("category", "name"))
    payment = document["payment"]
    assert list(payment) == ["payment_id", "provider", "amount", "succeeded_at"]
    assert payment == {
        "payment_id": str(payment_id),
        "provider": provider,
        "amount": ORDER_TOTAL,
        "succeeded_at": succeeded_at.isoformat(),
    }
    assert type(payment["amount"]) is int
    assert (
        sum(line["line_total_amount"] for line in order["lines"])
        == order["total_amount"]
        == payment["amount"]
    )
    assert body == json.dumps(document, ensure_ascii=False, separators=(",", ":"))


def test_demo_success_records_exactly_one_contract_event(
    session_factory: sessionmaker[Session],
) -> None:
    """Record one pending event with the exact Close contract body."""
    _, public_number, token = store_order_with_lines(session_factory)

    outcome = _demo_checkout(
        session_factory,
        public_number,
        token,
        close_integration=enabled_integration(),
    )

    assert outcome.response.payment_status is PaymentStatus.SUCCEEDED
    rows = outbox_rows(session_factory)
    assert len(rows) == 1
    row = rows[0]
    assert row.payment_id == SUCCEEDED_DEMO_PAYMENT_ID
    assert row.event_type == "payment.succeeded"
    assert row.status == CloseOutboxStatus.PENDING.value
    assert row.attempts == 0
    assert row.delivered_at is None
    assert row.last_http_status is None
    assert row.last_error_code is None
    _assert_contract_body(
        row.body,
        event_id=row.id,
        public_number=public_number,
        payment_id=SUCCEEDED_DEMO_PAYMENT_ID,
        provider="demo",
        succeeded_at=NOW,
    )
    assert "Kjøttkaker" in row.body
    assert CLOSE_SECRET not in row.body


def test_demo_failed_outcome_records_no_event(
    session_factory: sessionmaker[Session],
) -> None:
    """Record nothing when the deterministic demo outcome is not a success."""
    _, public_number, token = store_order_with_lines(session_factory)

    outcome = _demo_checkout(
        session_factory,
        public_number,
        token,
        close_integration=enabled_integration(),
        payment_id=FAILED_DEMO_PAYMENT_ID,
    )

    assert outcome.response.payment_status is PaymentStatus.FAILED
    assert outbox_rows(session_factory) == []


def test_stripe_success_records_exactly_one_contract_event(
    session_factory: sessionmaker[Session],
) -> None:
    """Record the event in the webhook transaction that marks the payment paid."""
    order_id, public_number, _ = store_order_with_lines(
        session_factory, data_origin=OrderDataOrigin.LIVE
    )
    payment = _store_pending_stripe_payment(session_factory, order_id)
    event = _completed_event(session_factory, order_id, payment)

    with session_factory() as session:
        process_verified_stripe_event(
            session, event, close_integration=enabled_integration()
        )
    with session_factory() as session:
        process_verified_stripe_event(
            session, event, close_integration=enabled_integration()
        )

    rows = outbox_rows(session_factory)
    assert len(rows) == 1
    _assert_contract_body(
        rows[0].body,
        event_id=rows[0].id,
        public_number=public_number,
        payment_id=payment.id,
        provider="stripe_test",
        succeeded_at=STRIPE_CREATED_AT,
    )
    with session_factory() as session:
        stored = session.get(Payment, payment.id)
        assert stored is not None
        assert stored.status == PaymentStatus.SUCCEEDED.value


def test_rolled_back_success_transaction_leaves_no_event(
    session_factory: sessionmaker[Session],
) -> None:
    """Discard the event together with the payment when the transaction aborts."""
    order_id, _, _ = store_order_with_lines(session_factory)
    payment = _store_pending_stripe_payment(session_factory, order_id)

    with pytest.raises(RuntimeError, match="synthetic abort"):
        with session_factory() as session, session.begin():
            order = session.get(Order, order_id)
            stored = session.get(Payment, payment.id)
            assert order is not None and stored is not None
            stored.status = PaymentStatus.SUCCEEDED.value
            stored.succeeded_at = NOW
            assert record_payment_succeeded(
                session,
                order=order,
                payment=stored,
                close_integration=enabled_integration(),
            )
            raise RuntimeError("synthetic abort")

    assert outbox_rows(session_factory) == []
    with session_factory() as session:
        stored = session.get(Payment, payment.id)
        assert stored is not None
        assert stored.status == PaymentStatus.PENDING.value


def test_repeated_record_in_one_transaction_keeps_payment_and_one_event(
    session_factory: sessionmaker[Session],
) -> None:
    """Use ON CONFLICT so a second call never fails the payment transaction."""
    order_id, _, _ = store_order_with_lines(session_factory)
    payment = _store_pending_stripe_payment(session_factory, order_id)

    with session_factory() as session, session.begin():
        order = session.get(Order, order_id)
        stored = session.get(Payment, payment.id)
        assert order is not None and stored is not None
        stored.status = PaymentStatus.SUCCEEDED.value
        stored.succeeded_at = NOW
        first = record_payment_succeeded(
            session,
            order=order,
            payment=stored,
            close_integration=enabled_integration(),
        )
        second = record_payment_succeeded(
            session,
            order=order,
            payment=stored,
            close_integration=enabled_integration(),
        )

    assert (first, second) == (True, False)
    assert len(outbox_rows(session_factory)) == 1
    with session_factory() as session:
        stored = session.get(Payment, payment.id)
        assert stored is not None
        assert stored.status == PaymentStatus.SUCCEEDED.value


def test_outbox_database_error_never_rolls_back_the_payment(
    session_factory: sessionmaker[Session],
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Contain an outbox insert failure in its savepoint and keep the payment."""
    first_order_id, _, _ = store_order_with_lines(session_factory)
    second_order_id, _, _ = store_order_with_lines(session_factory)
    first_payment = _store_pending_stripe_payment(session_factory, first_order_id)
    second_payment = _store_pending_stripe_payment(session_factory, second_order_id)
    reused_event_id = uuid4()

    with session_factory() as session, session.begin():
        order = session.get(Order, first_order_id)
        stored = session.get(Payment, first_payment.id)
        assert order is not None and stored is not None
        stored.status = PaymentStatus.SUCCEEDED.value
        stored.succeeded_at = NOW
        assert record_payment_succeeded(
            session,
            order=order,
            payment=stored,
            close_integration=enabled_integration(),
            event_id_provider=lambda: reused_event_id,
        )

    caplog.set_level(logging.WARNING, logger=close_events.__name__)
    with session_factory() as session, session.begin():
        order = session.get(Order, second_order_id)
        stored = session.get(Payment, second_payment.id)
        assert order is not None and stored is not None
        stored.status = PaymentStatus.SUCCEEDED.value
        stored.succeeded_at = NOW
        assert not record_payment_succeeded(
            session,
            order=order,
            payment=stored,
            close_integration=enabled_integration(),
            event_id_provider=lambda: reused_event_id,
        )

    with session_factory() as session:
        stored = session.get(Payment, second_payment.id)
        assert stored is not None
        assert stored.status == PaymentStatus.SUCCEEDED.value
    assert [row.payment_id for row in outbox_rows(session_factory)] == [
        first_payment.id
    ]
    assert "reason=database_error" in caplog.text
    assert str(reused_event_id) not in caplog.text


@pytest.mark.parametrize("close_integration", [None, CloseIntegrationConfig(False)])
def test_disabled_integration_records_nothing_and_logs_reason(
    session_factory: sessionmaker[Session],
    caplog: pytest.LogCaptureFixture,
    close_integration: CloseIntegrationConfig | None,
) -> None:
    """Skip the event with one informational reason when the integration is off."""
    _, public_number, token = store_order_with_lines(session_factory)
    caplog.set_level(logging.INFO, logger=close_events.__name__)

    outcome = _demo_checkout(
        session_factory,
        public_number,
        token,
        close_integration=close_integration,
    )

    assert outcome.response.payment_status is PaymentStatus.SUCCEEDED
    assert outbox_rows(session_factory) == []
    messages = [
        record.getMessage()
        for record in caplog.records
        if record.name == close_events.__name__
    ]
    assert messages == ["Close outbox event skipped: reason=integration_disabled"]
    assert public_number not in caplog.text


def test_non_nok_currency_records_nothing_and_logs_reason(
    session_factory: sessionmaker[Session],
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Skip non-NOK payments because Close accepts only NOK."""
    order_id, public_number, _ = store_order_with_lines(
        session_factory,
        currency="EUR",
        data_origin=OrderDataOrigin.LIVE,
    )
    payment = _store_pending_stripe_payment(session_factory, order_id, currency="EUR")
    event = _completed_event(session_factory, order_id, payment)
    caplog.set_level(logging.INFO, logger=close_events.__name__)

    with session_factory() as session:
        process_verified_stripe_event(
            session, event, close_integration=enabled_integration()
        )

    assert outbox_rows(session_factory) == []
    messages = [
        record.getMessage()
        for record in caplog.records
        if record.name == close_events.__name__
    ]
    assert messages == ["Close outbox event skipped: reason=unsupported_currency"]
    assert public_number not in caplog.text


def test_existing_succeeded_payments_are_not_backfilled(
    session_factory: sessionmaker[Session],
) -> None:
    """Never create events for payments that succeeded before the integration."""
    order_id, _, _ = store_order_with_lines(session_factory)
    payment = _store_pending_stripe_payment(session_factory, order_id)
    with session_factory.begin() as session:
        session.execute(
            update(Payment)
            .where(Payment.id == payment.id)
            .values(status=PaymentStatus.SUCCEEDED.value, succeeded_at=NOW)
        )

    transport = _RecordingTransport()
    application = create_app(
        settings=_enabled_settings(),
        session_factory=session_factory,
        close_webhook_transport=transport,
    )
    with TestClient(application):
        dispatcher = application.state.close_outbox_dispatcher
        assert dispatcher is not None
        assert dispatcher.run_once() == 0

    assert outbox_rows(session_factory) == []
    assert transport.bodies == []


def _enabled_settings(**overrides: object) -> Settings:
    values: dict[str, object] = {
        "_env_file": None,
        "database_url": None,
        "auth_jwt_secret": None,
        "stripe_secret_key": None,
        "close_integration_enabled": True,
        "close_webhook_url": "http://127.0.0.1:9/webhooks/registers/NH-WEB-1/payments",
        "close_webhook_secret": CLOSE_SECRET,
    }
    values.update(overrides)
    return Settings(**values)


def test_demo_router_passes_the_configured_integration(
    session_factory: sessionmaker[Session],
) -> None:
    """Prove the public demo checkout route records events when enabled."""
    _, public_number, token = store_order_with_lines(session_factory)
    transport = _RecordingTransport()
    application = create_app(
        settings=_enabled_settings(
            portfolio_demo_mode=True,
            payment_provider=PaymentProvider.DEMO.value,
        ),
        session_factory=session_factory,
        checkout_rate_limiter=FixedWindowRateLimiter(limit=100, window_seconds=60),
        checkout_now_provider=lambda: NOW,
        close_webhook_transport=transport,
    )
    original_checkout = demo_checkout.checkout_demo_order

    def checkout_with_success_id(session: Session, **kwargs: object):
        return original_checkout(
            session, **kwargs, payment_id_provider=lambda: SUCCEEDED_DEMO_PAYMENT_ID
        )

    with pytest.MonkeyPatch.context() as monkeypatch:
        monkeypatch.setattr(
            demo_checkout, "checkout_demo_order", checkout_with_success_id
        )
        with TestClient(application) as client:
            response = client.post(
                CHECKOUT_PATH.format(public_order_number=public_number),
                headers={
                    "Idempotency-Key": str(uuid4()),
                    "X-Order-Access-Token": token,
                },
            )
            assert response.status_code == 201
            assert response.json()["payment_status"] == "succeeded"
            rows = outbox_rows(session_factory)
            assert [row.payment_id for row in rows] == [SUCCEEDED_DEMO_PAYMENT_ID]

    assert [body.decode("utf-8") for body in transport.bodies] == [rows[0].body]


def test_stripe_webhook_router_passes_the_configured_integration(
    session_factory: sessionmaker[Session],
) -> None:
    """Prove the Stripe webhook route records events when enabled."""
    order_id, _, _ = store_order_with_lines(
        session_factory, data_origin=OrderDataOrigin.LIVE
    )
    payment = _store_pending_stripe_payment(session_factory, order_id)
    event = _completed_event(session_factory, order_id, payment)
    transport = _RecordingTransport()
    application = create_app(
        settings=_enabled_settings(),
        session_factory=session_factory,
        stripe_webhook_verifier=_StaticVerifier(event),  # type: ignore[arg-type]
        close_webhook_transport=transport,
    )

    with TestClient(application) as client:
        response = client.post(
            WEBHOOK_PATH,
            content=b"synthetic-body",
            headers={"Stripe-Signature": "synthetic-signature"},
        )
        assert response.status_code == 200
        rows = outbox_rows(session_factory)
        assert [row.payment_id for row in rows] == [payment.id]

    assert [body.decode("utf-8") for body in transport.bodies] == [rows[0].body]


@pytest.mark.parametrize("path_kind", ["demo", "stripe"])
def test_enabled_application_state_reaches_both_payment_paths(
    session_factory: sessionmaker[Session],
    path_kind: str,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Fail loudly if either route stops forwarding the trusted configuration."""
    received: list[CloseIntegrationConfig | None] = []
    if path_kind == "demo":
        original = demo_checkout.checkout_demo_order

        def spy_demo(session: Session, **kwargs: object):
            received.append(kwargs.get("close_integration"))  # type: ignore[arg-type]
            return original(session, **kwargs)

        monkeypatch.setattr(demo_checkout, "checkout_demo_order", spy_demo)
        _, public_number, token = store_order_with_lines(session_factory)
        application = create_app(
            settings=_enabled_settings(
                portfolio_demo_mode=True,
                payment_provider=PaymentProvider.DEMO.value,
            ),
            session_factory=session_factory,
            checkout_rate_limiter=FixedWindowRateLimiter(limit=100, window_seconds=60),
            close_webhook_transport=_RecordingTransport(),
        )
        with TestClient(application) as client:
            client.post(
                CHECKOUT_PATH.format(public_order_number=public_number),
                headers={
                    "Idempotency-Key": str(uuid4()),
                    "X-Order-Access-Token": token,
                },
            )
    else:
        from app.payments import webhook_router

        original_process = webhook_router.process_verified_stripe_event

        def spy_stripe(session: Session, event: object, **kwargs: object):
            received.append(kwargs.get("close_integration"))  # type: ignore[arg-type]
            return original_process(session, event, **kwargs)  # type: ignore[arg-type]

        monkeypatch.setattr(webhook_router, "process_verified_stripe_event", spy_stripe)
        order_id, _, _ = store_order_with_lines(
            session_factory, data_origin=OrderDataOrigin.LIVE
        )
        payment = _store_pending_stripe_payment(session_factory, order_id)
        application = create_app(
            settings=_enabled_settings(),
            session_factory=session_factory,
            stripe_webhook_verifier=_StaticVerifier(  # type: ignore[arg-type]
                _completed_event(session_factory, order_id, payment)
            ),
            close_webhook_transport=_RecordingTransport(),
        )
        with TestClient(application) as client:
            client.post(
                WEBHOOK_PATH,
                content=b"synthetic-body",
                headers={"Stripe-Signature": "synthetic-signature"},
            )

    assert len(received) == 1
    config = received[0]
    assert isinstance(config, CloseIntegrationConfig)
    assert config.enabled is True
    assert config.webhook_secret is not None
    assert config.webhook_secret.get_secret_value() == CLOSE_SECRET


def test_outbox_rows_have_no_foreign_keys(test_database_engine: Engine) -> None:
    """Keep the outbox outside the runtime-reset foreign-key graph."""
    from sqlalchemy import inspect

    inspector = inspect(test_database_engine)
    assert inspector.get_foreign_keys("close_outbox_events") == []
    assert {
        constraint["name"]
        for constraint in inspector.get_unique_constraints("close_outbox_events")
    } == {"uq_close_outbox_events_payment_id"}
