"""Shared PostgreSQL and fake-Close helpers for Close outbox integration tests."""

from __future__ import annotations

import hashlib
import hmac
import json
import threading
import time
from collections import deque
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass, field
from datetime import UTC, datetime, timedelta
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from uuid import UUID, uuid4

from pydantic import SecretStr
from sqlalchemy import delete, select
from sqlalchemy.engine import Engine
from sqlalchemy.orm import Session, sessionmaker

from app.categories.models import Category
from app.close_outbox.config import CloseIntegrationConfig
from app.close_outbox.models import CloseOutboxEvent
from app.menu.models import MenuItem
from app.orders.access import (
    generate_order_access_token,
    generate_public_order_number,
    hash_order_access_token,
)
from app.orders.models import Order, OrderItem, OrderStatusHistory
from app.orders.origins import OrderDataOrigin
from app.orders.statuses import OrderStatus
from app.payments.models import Payment, StripeEvent

CLOSE_SECRET = "close-outbox-synthetic-secret-" + "x" * 16
CLOSE_PATH = "/webhooks/registers/NH-WEB-1/payments"
SUCCEEDED_DEMO_PAYMENT_ID = UUID("00000000-0000-4000-8000-00000000000b")
LINE_SPECS = (
    (0, "Mains", "Kjøttkaker", 2, 18900),
    (1, "Drinks", "Eplemost", 1, 5900),
)
ORDER_TOTAL = sum(quantity * price for _, _, _, quantity, price in LINE_SPECS)


def enabled_integration(
    url: str = "http://127.0.0.1:9/unused",
) -> CloseIntegrationConfig:
    """Return an enabled integration configuration with the synthetic secret."""
    return CloseIntegrationConfig(
        enabled=True,
        webhook_url=url,
        webhook_secret=SecretStr(CLOSE_SECRET),
    )


def clear_outbox_and_orders(engine: Engine) -> None:
    """Delete outbox, payment and order rows created by Close outbox tests."""
    with engine.begin() as connection:
        connection.execute(delete(CloseOutboxEvent))
        connection.execute(delete(StripeEvent))
        connection.execute(delete(Payment))
        connection.execute(delete(OrderStatusHistory))
        connection.execute(delete(OrderItem))
        connection.execute(delete(Order))
        connection.execute(delete(MenuItem))
        connection.execute(delete(Category))


def store_order_with_lines(
    session_factory: sessionmaker[Session],
    *,
    currency: str = "NOK",
    order_type: str = "takeaway",
    data_origin: OrderDataOrigin = OrderDataOrigin.PORTFOLIO_RUNTIME,
) -> tuple[UUID, str, str]:
    """Store one created order with two snapshot lines and return its access data."""
    order_id = uuid4()
    public_number = generate_public_order_number()
    token = generate_order_access_token()
    with session_factory.begin() as session:
        category = Category(name=f"Category {uuid4().hex[:8]}")
        session.add(category)
        session.flush()
        menu_item_ids = []
        for _ in LINE_SPECS:
            menu_item = MenuItem(
                category_id=category.id,
                name=f"Item {uuid4().hex[:8]}",
                price_amount=100,
            )
            session.add(menu_item)
            session.flush()
            menu_item_ids.append(menu_item.id)
        session.add(
            Order(
                id=order_id,
                public_order_number=public_number,
                order_access_token_hash=hash_order_access_token(token),
                customer_user_id=None,
                order_type=order_type,
                table_id=None,
                table_number_snapshot=None,
                status=OrderStatus.CREATED.value,
                data_origin=data_origin.value,
                currency=currency,
                subtotal_amount=ORDER_TOTAL,
                total_amount=ORDER_TOTAL,
            )
        )
        session.flush()
        # Insert in reverse position order to prove the body sorts by position.
        for (position, category_name, name, quantity, price), menu_item_id in zip(
            reversed(LINE_SPECS), reversed(menu_item_ids), strict=True
        ):
            session.add(
                OrderItem(
                    order_id=order_id,
                    menu_item_id=menu_item_id,
                    position=position,
                    category_name_snapshot=category_name,
                    name_snapshot=name,
                    quantity=quantity,
                    unit_price_amount=price,
                    line_total_amount=quantity * price,
                )
            )
    return order_id, public_number, token


def outbox_rows(session_factory: sessionmaker[Session]) -> list[CloseOutboxEvent]:
    """Return every outbox row in creation order, detached from the session."""
    with session_factory() as session:
        rows = list(
            session.scalars(
                select(CloseOutboxEvent).order_by(
                    CloseOutboxEvent.created_at, CloseOutboxEvent.id
                )
            ).all()
        )
        session.expunge_all()
        return rows


class MutableClock:
    """Provide a controllable aware UTC clock anchored at the real current time."""

    def __init__(self, start: datetime | None = None) -> None:
        """Start at ``start`` or slightly after the current UTC time.

        The small lead keeps rows created with the database clock due.
        """
        self._now = start or datetime.now(UTC) + timedelta(seconds=5)
        self._lock = threading.Lock()

    def __call__(self) -> datetime:
        """Return the current fake time."""
        with self._lock:
            return self._now

    def advance(self, delta: timedelta) -> None:
        """Move the fake time forward."""
        with self._lock:
            self._now += delta


@dataclass(frozen=True)
class ScriptedResponse:
    """Describe one fake Close response."""

    status: int
    body: dict[str, object] | None = None
    delay_seconds: float = 0.0


@dataclass
class ReceivedRequest:
    """Record exactly what the fake Close server received."""

    body: bytes
    timestamp: str | None
    signature: str | None
    signature_valid: bool
    content_type: str | None


@dataclass
class FakeCloseServer:
    """Hold the scripted responses and the received requests of one server."""

    url: str
    responses: deque[ScriptedResponse] = field(default_factory=deque)
    received: list[ReceivedRequest] = field(default_factory=list)
    lock: threading.Lock = field(default_factory=threading.Lock)

    def script(self, *responses: ScriptedResponse) -> None:
        """Queue responses returned in order to validly signed requests."""
        with self.lock:
            self.responses.extend(responses)


def _expected_signature(timestamp: str, body: bytes) -> str:
    message = timestamp.encode("ascii") + b"." + body
    digest = hmac.new(CLOSE_SECRET.encode("utf-8"), message, hashlib.sha256)
    return "sha256=" + digest.hexdigest()


@contextmanager
def fake_close_server() -> Iterator[FakeCloseServer]:
    """Run one local HTTP server that verifies signatures like Close."""
    state: FakeCloseServer | None = None

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args: object) -> None:  # noqa: A002
            return None

        def do_POST(self) -> None:  # noqa: N802
            assert state is not None
            length = int(self.headers.get("Content-Length", "0"))
            body = self.rfile.read(length)
            timestamp = self.headers.get("X-NH-Timestamp")
            signature = self.headers.get("X-NH-Signature")
            valid = (
                self.path == CLOSE_PATH
                and timestamp is not None
                and timestamp.isdecimal()
                and abs(int(time.time()) - int(timestamp)) <= 300
                and signature is not None
                and hmac.compare_digest(signature, _expected_signature(timestamp, body))
            )
            with state.lock:
                state.received.append(
                    ReceivedRequest(
                        body=body,
                        timestamp=timestamp,
                        signature=signature,
                        signature_valid=valid,
                        content_type=self.headers.get("Content-Type"),
                    )
                )
                scripted = (
                    state.responses.popleft()
                    if valid and state.responses
                    else ScriptedResponse(201, {"status": "recorded"})
                )
            if not valid:
                scripted = ScriptedResponse(401, {"error_code": "invalid_signature"})
            if scripted.delay_seconds:
                time.sleep(scripted.delay_seconds)
            payload = (
                b"" if scripted.body is None else json.dumps(scripted.body).encode()
            )
            try:
                self.send_response(scripted.status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(payload)))
                self.end_headers()
                self.wfile.write(payload)
            except (BrokenPipeError, ConnectionResetError, ConnectionAbortedError):
                return

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    state = FakeCloseServer(url=f"http://127.0.0.1:{server.server_port}{CLOSE_PATH}")
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield state
    finally:
        server.shutdown()
        server.server_close()
        thread.join(5)
