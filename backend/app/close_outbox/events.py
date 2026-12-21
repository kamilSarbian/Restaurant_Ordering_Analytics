"""Record Close payment events inside the payment-success transaction."""

from __future__ import annotations

import json
import logging
from collections.abc import Callable
from datetime import UTC
from uuid import UUID, uuid4

from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from app.close_outbox.config import CloseIntegrationConfig
from app.close_outbox.models import CloseOutboxEvent, CloseOutboxStatus
from app.orders.models import Order
from app.payments.models import Payment
from app.payments.statuses import PaymentStatus

PAYMENT_SUCCEEDED_EVENT_TYPE = "payment.succeeded"
CLOSE_SUPPORTED_CURRENCY = "NOK"
SKIP_REASON_DISABLED = "integration_disabled"
SKIP_REASON_CURRENCY = "unsupported_currency"
LOGGER = logging.getLogger(__name__)


def build_payment_succeeded_body(
    *,
    event_id: UUID,
    order: Order,
    payment: Payment,
) -> str:
    """Serialize the exact Close ``payment.succeeded`` contract body once.

    Args:
        event_id: Stable outbox event identifier.
        order: Locked order that owns the succeeded payment.
        payment: Payment that has just become succeeded.

    Returns:
        Compact JSON text whose UTF-8 bytes are sent unchanged on every attempt.

    Raises:
        ValueError: If the payment is not a timezone-aware succeeded payment.
    """
    succeeded_at = payment.succeeded_at
    if (
        payment.status != PaymentStatus.SUCCEEDED.value
        or succeeded_at is None
        or succeeded_at.tzinfo is None
        or succeeded_at.utcoffset() is None
    ):
        raise ValueError("Close events require one aware succeeded payment")
    succeeded_at_text = succeeded_at.astimezone(UTC).isoformat()
    lines = [
        {
            "position": item.position,
            "category": item.category_name_snapshot,
            "name": item.name_snapshot,
            "quantity": item.quantity,
            "unit_price_amount": item.unit_price_amount,
            "line_total_amount": item.line_total_amount,
        }
        for item in sorted(order.items, key=lambda item: item.position)
    ]
    document = {
        "event_id": str(event_id),
        "event_type": PAYMENT_SUCCEEDED_EVENT_TYPE,
        "occurred_at": succeeded_at_text,
        "order": {
            "public_order_number": order.public_order_number,
            "order_type": order.order_type,
            "currency": order.currency,
            "total_amount": order.total_amount,
            "lines": lines,
        },
        "payment": {
            "payment_id": str(payment.id),
            "provider": payment.provider,
            "amount": payment.amount,
            "succeeded_at": succeeded_at_text,
        },
    }
    return json.dumps(document, ensure_ascii=False, separators=(",", ":"))


def record_payment_succeeded(
    session: Session,
    *,
    order: Order,
    payment: Payment,
    close_integration: CloseIntegrationConfig | None,
    event_id_provider: Callable[[], UUID] = uuid4,
) -> bool:
    """Write one Close outbox event in the caller's active transaction.

    The insert runs in a savepoint with ``ON CONFLICT (payment_id) DO NOTHING``,
    so a repeated call or an outbox failure never rolls back the payment.

    Args:
        session: Session inside the transaction that marks the payment succeeded.
        order: Locked order that owns the payment.
        payment: Payment that has just become succeeded.
        close_integration: Trusted integration configuration, or ``None``.
        event_id_provider: Event identifier generator and test seam.

    Returns:
        ``True`` when a new outbox event was inserted, otherwise ``False``.
    """
    if close_integration is None or not close_integration.enabled:
        LOGGER.info("Close outbox event skipped: reason=%s", SKIP_REASON_DISABLED)
        return False
    if payment.currency != CLOSE_SUPPORTED_CURRENCY:
        LOGGER.info("Close outbox event skipped: reason=%s", SKIP_REASON_CURRENCY)
        return False

    session.flush()
    event_id = event_id_provider()
    try:
        body = build_payment_succeeded_body(
            event_id=event_id,
            order=order,
            payment=payment,
        )
    except (TypeError, ValueError):
        LOGGER.warning("Close outbox event not recorded: reason=invalid_payload")
        return False

    statement = (
        insert(CloseOutboxEvent)
        .values(
            id=event_id,
            payment_id=payment.id,
            event_type=PAYMENT_SUCCEEDED_EVENT_TYPE,
            body=body,
            status=CloseOutboxStatus.PENDING.value,
            attempts=0,
        )
        .on_conflict_do_nothing(index_elements=[CloseOutboxEvent.payment_id])
        .returning(CloseOutboxEvent.id)
    )
    try:
        with session.begin_nested():
            inserted_id = session.execute(statement).scalar_one_or_none()
    except SQLAlchemyError:
        LOGGER.warning("Close outbox event not recorded: reason=database_error")
        return False
    return inserted_id is not None
