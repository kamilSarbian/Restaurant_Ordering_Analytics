"""PostgreSQL and HTTP tests for the administrator Close outbox summary."""

from __future__ import annotations

from collections.abc import Generator
from datetime import UTC, datetime, timedelta
from uuid import UUID, uuid4

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import delete
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.auth.demo_admin import (
    DEMO_ADMIN_DISABLED_PASSWORD_HASH,
    DEMO_ADMIN_EMAIL,
    DEMO_ADMIN_ID,
)
from app.auth.models import User
from app.auth.roles import UserRole
from app.auth.service import UserTokenService
from app.close_outbox.models import CloseOutboxEvent
from app.core.config import Settings
from app.database.session import create_session_factory
from app.main import create_app
from tests.integration.close_outbox_support import clear_outbox_and_orders

pytestmark = pytest.mark.integration

SUMMARY_PATH = "/api/v1/admin/close-outbox/summary"
SYNTHETIC_SECRET = "s" * 32
NOW = datetime(2026, 12, 21, 12, tzinfo=UTC)
BODY_MARKER = "close-outbox-body-marker"


@pytest.fixture(autouse=True)
def empty_tables(test_database_engine: Engine) -> Generator[None, None, None]:
    """Isolate outbox and identity rows."""
    clear_outbox_and_orders(test_database_engine)
    with test_database_engine.begin() as connection:
        connection.execute(delete(User))
    try:
        yield
    finally:
        clear_outbox_and_orders(test_database_engine)
        with test_database_engine.begin() as connection:
            connection.execute(delete(User))


@pytest.fixture
def session_factory(test_database_engine: Engine) -> sessionmaker[Session]:
    """Provide sessions bound to the isolated PostgreSQL database."""
    return create_session_factory(test_database_engine)


@pytest.fixture
def token_service() -> UserTokenService:
    """Create deterministic synthetic tokens."""
    return UserTokenService(SYNTHETIC_SECRET, now_provider=lambda: NOW)


def _store_user(
    session_factory: sessionmaker[Session],
    *,
    role: UserRole,
    user_id: UUID | None = None,
    email: str | None = None,
    password_hash: str = "synthetic-argon2id-hash",
) -> UUID:
    with session_factory.begin() as session:
        user = User(
            id=user_id or uuid4(),
            email=email or f"close-outbox-{uuid4().hex}@example.com",
            password_hash=password_hash,
            role=role,
            is_active=True,
        )
        session.add(user)
        session.flush()
        return user.id


def _store_rows(session_factory: sessionmaker[Session]) -> None:
    base = NOW - timedelta(hours=2)
    rows = [
        CloseOutboxEvent(
            id=uuid4(),
            payment_id=uuid4(),
            event_type="payment.succeeded",
            body=f'{{"marker":"{BODY_MARKER}"}}',
            status="delivered",
            attempts=1,
            last_attempt_at=base,
            last_http_status=201,
            delivered_at=base + timedelta(seconds=minutes),
        )
        for minutes in (1, 5)
    ]
    rows.append(
        CloseOutboxEvent(
            id=uuid4(),
            payment_id=uuid4(),
            event_type="payment.succeeded",
            body=f'{{"marker":"{BODY_MARKER}"}}',
            status="pending",
            attempts=3,
            last_attempt_at=base + timedelta(minutes=30),
            last_http_status=503,
            last_error_code="http_503",
        )
    )
    rows.append(
        CloseOutboxEvent(
            id=uuid4(),
            payment_id=uuid4(),
            event_type="payment.succeeded",
            body=f'{{"marker":"{BODY_MARKER}"}}',
            status="failed",
            attempts=1,
            last_attempt_at=base + timedelta(minutes=45),
            last_http_status=422,
            last_error_code="http_422",
        )
    )
    rows.append(
        CloseOutboxEvent(
            id=uuid4(),
            payment_id=uuid4(),
            event_type="payment.succeeded",
            body=f'{{"marker":"{BODY_MARKER}"}}',
        )
    )
    with session_factory.begin() as session:
        session.add_all(rows)


def _client(
    session_factory: sessionmaker[Session],
    token_service: UserTokenService,
    *,
    demo: bool,
) -> TestClient:
    settings = Settings(
        _env_file=None,
        database_url=None,
        auth_jwt_secret=None,
        portfolio_demo_mode=demo,
        payment_provider="demo" if demo else "stripe_test",
    )
    return TestClient(
        create_app(
            settings=settings,
            session_factory=session_factory,
            user_token_service=token_service,
        )
    )


def test_admin_reads_counts_and_recent_error_codes_without_event_content(
    session_factory: sessionmaker[Session],
    token_service: UserTokenService,
) -> None:
    """Return aggregates and codes only, never bodies or identifiers."""
    admin_id = _store_user(session_factory, role=UserRole.ADMIN)
    _store_rows(session_factory)

    with _client(session_factory, token_service, demo=False) as client:
        response = client.get(
            SUMMARY_PATH,
            headers={
                "Authorization": f"Bearer {token_service.create_access_token(admin_id)}"
            },
        )

    assert response.status_code == 200
    assert BODY_MARKER not in response.text
    document = response.json()
    assert document == {
        "integration_enabled": False,
        "pending": 2,
        "delivered": 2,
        "failed": 1,
        "last_delivered_at": "2026-12-21T10:00:05Z",
        "recent_errors": [
            {
                "status": "failed",
                "error_code": "http_422",
                "http_status": 422,
                "attempts": 1,
                "last_attempt_at": "2026-12-21T10:45:00Z",
            },
            {
                "status": "pending",
                "error_code": "http_503",
                "http_status": 503,
                "attempts": 3,
                "last_attempt_at": "2026-12-21T10:30:00Z",
            },
        ],
    }


def test_demo_admin_reads_summary_in_portfolio_mode(
    session_factory: sessionmaker[Session],
    token_service: UserTokenService,
) -> None:
    """Allow the exact demo administrator in the portfolio runtime."""
    _store_user(
        session_factory,
        role=UserRole.ADMIN,
        user_id=DEMO_ADMIN_ID,
        email=DEMO_ADMIN_EMAIL,
        password_hash=DEMO_ADMIN_DISABLED_PASSWORD_HASH,
    )

    with _client(session_factory, token_service, demo=True) as client:
        response = client.get(
            SUMMARY_PATH,
            headers={
                "Authorization": (
                    f"Bearer {token_service.create_access_token(DEMO_ADMIN_ID)}"
                )
            },
        )

    assert response.status_code == 200
    assert response.json()["pending"] == 0
    assert response.json()["last_delivered_at"] is None


@pytest.mark.parametrize("demo", [False, True])
def test_non_admin_and_wrong_runtime_identity_are_denied(
    session_factory: sessionmaker[Session],
    token_service: UserTokenService,
    demo: bool,
) -> None:
    """Deny customers, and ordinary administrators in the portfolio runtime."""
    customer_id = _store_user(session_factory, role=UserRole.CUSTOMER)
    admin_id = _store_user(session_factory, role=UserRole.ADMIN)

    with _client(session_factory, token_service, demo=demo) as client:
        anonymous = client.get(SUMMARY_PATH)
        customer = client.get(
            SUMMARY_PATH,
            headers={
                "Authorization": (
                    f"Bearer {token_service.create_access_token(customer_id)}"
                )
            },
        )
        admin = client.get(
            SUMMARY_PATH,
            headers={
                "Authorization": f"Bearer {token_service.create_access_token(admin_id)}"
            },
        )

    assert anonymous.status_code == 401
    assert customer.status_code == 403
    assert admin.status_code == (403 if demo else 200)
