"""Read-only aggregate queries over the Close outbox."""

from __future__ import annotations

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.auth.models import User
from app.close_outbox.models import CloseOutboxEvent, CloseOutboxStatus
from app.close_outbox.schemas import CloseOutboxRecentError, CloseOutboxSummaryResponse
from app.orders.admin_service import resolve_admin_order_read_origin_scope

RECENT_ERROR_LIMIT = 10


def get_close_outbox_summary(
    session: Session,
    *,
    current_user: User,
    portfolio_demo_mode: bool | None,
    payment_provider: str | None,
    integration_enabled: bool,
) -> CloseOutboxSummaryResponse:
    """Return delivery counts and recent error codes for one administrator.

    Args:
        session: Request-scoped SQLAlchemy session.
        current_user: Freshly loaded authenticated administrator.
        portfolio_demo_mode: Trusted application-scoped demo-mode state.
        payment_provider: Trusted application-scoped payment-provider state.
        integration_enabled: Whether this runtime records and sends events.

    Returns:
        Aggregate counts, the last delivery time and recent error codes. Event
        bodies and order identifiers are never returned.

    Raises:
        AdminOrderReadDeniedError: If identity or runtime forbids the read.
    """
    resolve_admin_order_read_origin_scope(
        current_user=current_user,
        portfolio_demo_mode=portfolio_demo_mode,
        payment_provider=payment_provider,
    )
    counts = {status.value: 0 for status in CloseOutboxStatus}
    for status, count in session.execute(
        select(CloseOutboxEvent.status, func.count()).group_by(CloseOutboxEvent.status)
    ):
        counts[status] = int(count)
    last_delivered_at = session.scalar(select(func.max(CloseOutboxEvent.delivered_at)))
    recent_rows = session.execute(
        select(
            CloseOutboxEvent.status,
            CloseOutboxEvent.last_error_code,
            CloseOutboxEvent.last_http_status,
            CloseOutboxEvent.attempts,
            CloseOutboxEvent.last_attempt_at,
        )
        .where(
            CloseOutboxEvent.last_error_code.is_not(None),
            CloseOutboxEvent.status != CloseOutboxStatus.DELIVERED.value,
        )
        .order_by(
            CloseOutboxEvent.last_attempt_at.desc().nulls_last(),
            CloseOutboxEvent.id.asc(),
        )
        .limit(RECENT_ERROR_LIMIT)
    ).all()
    return CloseOutboxSummaryResponse(
        integration_enabled=integration_enabled,
        pending=counts[CloseOutboxStatus.PENDING.value],
        delivered=counts[CloseOutboxStatus.DELIVERED.value],
        failed=counts[CloseOutboxStatus.FAILED.value],
        last_delivered_at=last_delivered_at,
        recent_errors=[
            CloseOutboxRecentError(
                status=row.status,
                error_code=row.last_error_code,
                http_status=row.last_http_status,
                attempts=row.attempts,
                last_attempt_at=row.last_attempt_at,
            )
            for row in recent_rows
        ],
    )
