"""PostgreSQL and HTTP tests for the Close outbox dispatcher."""

from __future__ import annotations

import logging
import threading
from collections.abc import Generator
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import update
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.close_outbox import dispatcher as dispatcher_module
from app.close_outbox.dispatcher import (
    CloseOutboxDispatcher,
    CloseTransportNetworkError,
    UrllibCloseWebhookTransport,
    retry_delay,
)
from app.close_outbox.events import build_payment_succeeded_body
from app.close_outbox.models import CloseOutboxEvent, CloseOutboxStatus
from app.core.config import Settings
from app.database.session import create_session_factory
from app.main import create_app
from app.orders.models import Order
from app.payments.models import Payment
from app.payments.statuses import PaymentStatus
from tests.integration.close_outbox_support import (
    CLOSE_SECRET,
    FakeCloseServer,
    MutableClock,
    ScriptedResponse,
    clear_outbox_and_orders,
    enabled_integration,
    fake_close_server,
    outbox_rows,
    store_order_with_lines,
)

pytestmark = pytest.mark.integration


@pytest.fixture(autouse=True)
def empty_tables(test_database_engine: Engine) -> Generator[None, None, None]:
    """Isolate every case from other outbox and order rows."""
    clear_outbox_and_orders(test_database_engine)
    try:
        yield
    finally:
        clear_outbox_and_orders(test_database_engine)


@pytest.fixture(autouse=True)
def enabled_dispatcher_logger(monkeypatch: pytest.MonkeyPatch) -> None:
    """Re-enable the module logger that Alembic's fileConfig disables."""
    monkeypatch.setattr(dispatcher_module.LOGGER, "disabled", False)


@pytest.fixture
def session_factory(test_database_engine: Engine) -> sessionmaker[Session]:
    """Provide sessions bound to the isolated PostgreSQL database."""
    return create_session_factory(test_database_engine)


@pytest.fixture
def close_server() -> Generator[FakeCloseServer, None, None]:
    """Run one fake Close endpoint that verifies the real HMAC signature."""
    with fake_close_server() as server:
        yield server


def _store_event(
    session_factory: sessionmaker[Session],
    *,
    created_at: datetime | None = None,
) -> CloseOutboxEvent:
    """Store one pending outbox event built from a real order and payment."""
    order_id, _, _ = store_order_with_lines(session_factory)
    event_id = uuid4()
    with session_factory.begin() as session:
        order = session.get(Order, order_id)
        assert order is not None
        payment = Payment(
            id=uuid4(),
            order_id=order.id,
            status=PaymentStatus.SUCCEEDED.value,
            amount=order.total_amount,
            currency=order.currency,
            request_idempotency_key=uuid4(),
            provider="demo",
            provider_idempotency_key=f"demo-runtime:v1:{uuid4().hex}",
            succeeded_at=datetime.now(UTC),
        )
        session.add(payment)
        session.flush()
        row = CloseOutboxEvent(
            id=event_id,
            payment_id=payment.id,
            event_type="payment.succeeded",
            body=build_payment_succeeded_body(
                event_id=event_id, order=order, payment=payment
            ),
        )
        session.add(row)
        session.flush()
        if created_at is not None:
            session.execute(
                update(CloseOutboxEvent)
                .where(CloseOutboxEvent.id == event_id)
                .values(created_at=created_at, next_attempt_at=created_at)
            )
    stored = _row(session_factory, event_id)
    return stored


def _row(session_factory: sessionmaker[Session], event_id: UUID) -> CloseOutboxEvent:
    with session_factory() as session:
        row = session.get(CloseOutboxEvent, event_id)
        assert row is not None
        session.expunge(row)
        return row


def _dispatcher(
    session_factory: sessionmaker[Session],
    server: FakeCloseServer,
    clock: MutableClock,
    **options: object,
) -> CloseOutboxDispatcher:
    return CloseOutboxDispatcher(
        session_factory=session_factory,
        config=enabled_integration(server.url),
        now_provider=clock,
        **options,  # type: ignore[arg-type]
    )


@pytest.mark.parametrize(
    ("response", "expected_status", "expected_code", "retried"),
    [
        (ScriptedResponse(201, {"status": "recorded"}), "delivered", None, False),
        (
            ScriptedResponse(200, {"status": "duplicate_ignored"}),
            "delivered",
            None,
            False,
        ),
        (
            ScriptedResponse(409, {"error_code": "payment_already_recorded"}),
            "delivered",
            "payment_already_recorded",
            False,
        ),
        (
            ScriptedResponse(409, {"error_code": "register_capacity_reached"}),
            "pending",
            "register_capacity_reached",
            True,
        ),
        (
            ScriptedResponse(429, {"error_code": "rate_limited", "retry": 30}),
            "pending",
            "http_429",
            True,
        ),
        (ScriptedResponse(500), "pending", "http_500", True),
        (ScriptedResponse(503), "pending", "http_503", True),
        (
            ScriptedResponse(409, {"error_code": "event_payload_mismatch"}),
            "failed",
            "event_payload_mismatch",
            False,
        ),
        (
            ScriptedResponse(400, {"error_code": "malformed_json"}),
            "failed",
            "http_400",
            False,
        ),
        (
            ScriptedResponse(401, {"error_code": "invalid_signature"}),
            "failed",
            "http_401",
            False,
        ),
        (ScriptedResponse(404), "failed", "http_404", False),
        (
            ScriptedResponse(422, {"error_code": "unsupported_currency"}),
            "failed",
            "http_422",
            False,
        ),
        (
            ScriptedResponse(200, {"status": "recorded"}),
            "failed",
            "http_200_unexpected",
            False,
        ),
    ],
)
def test_each_close_response_maps_to_status_and_next_attempt(
    session_factory: sessionmaker[Session],
    close_server: FakeCloseServer,
    response: ScriptedResponse,
    expected_status: str,
    expected_code: str | None,
    retried: bool,
) -> None:
    """Classify every Close answer and schedule retries from the injected clock."""
    clock = MutableClock()
    event = _store_event(session_factory)
    close_server.script(response)

    assert _dispatcher(session_factory, close_server, clock).run_once() == 1

    stored = _row(session_factory, event.id)
    assert len(close_server.received) == 1
    assert close_server.received[0].signature_valid is True
    assert close_server.received[0].content_type == "application/json"
    assert stored.status == expected_status
    assert stored.attempts == 1
    assert stored.last_attempt_at == clock()
    assert stored.last_http_status == response.status
    assert stored.last_error_code == (
        None if expected_status == "delivered" else expected_code
    )
    if expected_status == "delivered":
        assert stored.delivered_at == clock()
    else:
        assert stored.delivered_at is None
    if retried:
        assert stored.next_attempt_at == clock() + timedelta(seconds=30)
    else:
        assert stored.next_attempt_at == clock() + timedelta(
            seconds=dispatcher_module.REQUEST_TIMEOUT_SECONDS
            + dispatcher_module.LEASE_MARGIN_SECONDS
        )


def test_retry_sends_identical_body_bytes_with_a_new_signature(
    session_factory: sessionmaker[Session],
    close_server: FakeCloseServer,
) -> None:
    """Re-sign each attempt while always sending the stored body bytes."""
    clock = MutableClock()
    event = _store_event(session_factory)
    close_server.script(
        ScriptedResponse(503),
        ScriptedResponse(429),
        ScriptedResponse(201, {"status": "recorded"}),
    )
    dispatcher = _dispatcher(session_factory, close_server, clock)

    assert dispatcher.run_once() == 1
    assert dispatcher.run_once() == 0
    clock.advance(timedelta(seconds=30))
    assert dispatcher.run_once() == 1
    assert _row(session_factory, event.id).next_attempt_at == clock() + timedelta(
        seconds=60
    )
    clock.advance(timedelta(seconds=60))
    assert dispatcher.run_once() == 1

    stored = _row(session_factory, event.id)
    assert stored.status == CloseOutboxStatus.DELIVERED.value
    assert stored.attempts == 3
    received = close_server.received
    assert len(received) == 3
    assert all(request.signature_valid for request in received)
    assert {request.body for request in received} == {event.body.encode("utf-8")}
    assert len({request.timestamp for request in received}) == 3
    assert len({request.signature for request in received}) == 3


def test_parallel_dispatchers_never_send_one_event_twice(
    session_factory: sessionmaker[Session],
    close_server: FakeCloseServer,
) -> None:
    """Use row claims with SKIP LOCKED so concurrent loops share work safely."""
    clock = MutableClock()
    events = [_store_event(session_factory) for _ in range(12)]
    close_server.script(
        *(
            ScriptedResponse(201, {"status": "recorded"}, delay_seconds=0.05)
            for _ in events
        )
    )
    dispatchers = [
        _dispatcher(session_factory, close_server, clock, batch_size=50)
        for _ in range(3)
    ]
    barrier = threading.Barrier(len(dispatchers))
    processed: list[int] = []
    lock = threading.Lock()

    def run(dispatcher: CloseOutboxDispatcher) -> None:
        barrier.wait()
        count = dispatcher.run_once()
        with lock:
            processed.append(count)

    threads = [threading.Thread(target=run, args=(item,)) for item in dispatchers]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join(30)

    assert sum(processed) == len(events)
    bodies = [request.body for request in close_server.received]
    assert len(bodies) == len(events)
    assert len(set(bodies)) == len(events)
    assert {row.status for row in outbox_rows(session_factory)} == {"delivered"}
    assert {row.attempts for row in outbox_rows(session_factory)} == {1}


def test_timeout_is_retried_with_backoff(
    session_factory: sessionmaker[Session],
    close_server: FakeCloseServer,
) -> None:
    """Treat a slow Close as a transient timeout."""
    clock = MutableClock()
    event = _store_event(session_factory)
    close_server.script(ScriptedResponse(201, {"status": "recorded"}, delay_seconds=2))

    dispatcher = _dispatcher(
        session_factory, close_server, clock, request_timeout_seconds=0.3
    )
    assert dispatcher.run_once() == 1

    stored = _row(session_factory, event.id)
    assert stored.status == CloseOutboxStatus.PENDING.value
    assert stored.last_error_code == "timeout"
    assert stored.last_http_status is None
    assert stored.next_attempt_at == clock() + timedelta(seconds=30)


def test_network_error_is_retried(
    session_factory: sessionmaker[Session],
) -> None:
    """Treat an unreachable endpoint as a transient network error."""
    clock = MutableClock()
    event = _store_event(session_factory)
    dispatcher = CloseOutboxDispatcher(
        session_factory=session_factory,
        config=enabled_integration(
            "http://close-outbox.invalid/webhooks/registers/NH-WEB-1/payments"
        ),
        now_provider=clock,
        request_timeout_seconds=2,
    )

    assert dispatcher.run_once() == 1

    stored = _row(session_factory, event.id)
    assert stored.status == CloseOutboxStatus.PENDING.value
    assert stored.last_error_code == "network_error"


def test_transient_failures_stop_after_seven_days(
    session_factory: sessionmaker[Session],
    close_server: FakeCloseServer,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """Fail an event whose next retry would fall outside the seven-day window."""
    clock = MutableClock()
    young = _store_event(
        session_factory, created_at=clock() - timedelta(days=6, hours=23)
    )
    old = _store_event(
        session_factory,
        created_at=clock() - timedelta(days=7) + timedelta(seconds=10),
    )
    close_server.script(ScriptedResponse(503), ScriptedResponse(503))
    caplog.set_level(logging.INFO, logger=dispatcher_module.__name__)

    assert _dispatcher(session_factory, close_server, clock).run_once() == 2

    assert _row(session_factory, young.id).status == CloseOutboxStatus.PENDING.value
    expired = _row(session_factory, old.id)
    assert expired.status == CloseOutboxStatus.FAILED.value
    assert expired.last_error_code == "retry_window_expired"
    assert expired.last_http_status == 503
    assert CLOSE_SECRET not in caplog.text
    assert old.body not in caplog.text
    for request in close_server.received:
        assert request.signature is not None
        assert request.signature not in caplog.text


def test_retry_delay_doubles_and_caps_at_one_hour() -> None:
    """Grow 30 s, 1 min, 2 min ... and never exceed one hour."""
    assert [retry_delay(attempt).total_seconds() for attempt in range(1, 10)] == [
        30,
        60,
        120,
        240,
        480,
        960,
        1920,
        3600,
        3600,
    ]
    assert retry_delay(10_000) == timedelta(hours=1)


def test_lost_claim_does_not_overwrite_newer_state(
    session_factory: sessionmaker[Session],
    close_server: FakeCloseServer,
) -> None:
    """Discard a late result when another claim already advanced the event."""
    clock = MutableClock()
    event = _store_event(session_factory)

    class AdvancingTransport(UrllibCloseWebhookTransport):
        def post(self, url: str, **kwargs: object):  # type: ignore[override]
            with session_factory.begin() as session:
                session.execute(
                    update(CloseOutboxEvent)
                    .where(CloseOutboxEvent.id == event.id)
                    .values(attempts=CloseOutboxEvent.attempts + 1)
                )
            return super().post(url, **kwargs)  # type: ignore[arg-type]

    dispatcher = CloseOutboxDispatcher(
        session_factory=session_factory,
        config=enabled_integration(close_server.url),
        transport=AdvancingTransport(),
        now_provider=clock,
    )
    assert dispatcher.run_once() == 1

    stored = _row(session_factory, event.id)
    assert stored.status == CloseOutboxStatus.PENDING.value
    assert stored.attempts == 2


def test_lifespan_starts_wakes_and_stops_the_dispatcher(
    session_factory: sessionmaker[Session],
    close_server: FakeCloseServer,
) -> None:
    """Run the dispatcher only while the application lifespan is active."""
    settings = Settings(
        _env_file=None,
        database_url=None,
        auth_jwt_secret=None,
        stripe_secret_key=None,
        close_integration_enabled=True,
        close_webhook_url=close_server.url,
        close_webhook_secret=CLOSE_SECRET,
    )
    application = create_app(settings=settings, session_factory=session_factory)

    with TestClient(application):
        dispatcher = application.state.close_outbox_dispatcher
        assert isinstance(dispatcher, CloseOutboxDispatcher)
        assert dispatcher.is_running
        event = _store_event(session_factory)
        dispatcher.wake()
        deadline = datetime.now(UTC) + timedelta(seconds=10)
        while datetime.now(UTC) < deadline:
            if _row(session_factory, event.id).status == "delivered":
                break
            threading.Event().wait(0.05)
        assert _row(session_factory, event.id).status == "delivered"

    assert application.state.close_outbox_dispatcher is None
    assert not dispatcher.is_running


def test_disabled_integration_starts_no_dispatcher(
    session_factory: sessionmaker[Session],
) -> None:
    """Keep the background loop off unless the integration is enabled."""
    application = create_app(
        settings=Settings(_env_file=None, database_url=None, auth_jwt_secret=None),
        session_factory=session_factory,
    )
    with TestClient(application):
        assert application.state.close_outbox_dispatcher is None
        assert not any(
            thread.name == "close-outbox-dispatcher" for thread in threading.enumerate()
        )


def test_transport_maps_unresolvable_host_to_network_error() -> None:
    """Expose only the typed network error for unreachable endpoints."""
    with pytest.raises(CloseTransportNetworkError):
        UrllibCloseWebhookTransport().post(
            "http://close-outbox.invalid/unreachable",
            body=b"{}",
            headers={},
            timeout_seconds=2,
        )
