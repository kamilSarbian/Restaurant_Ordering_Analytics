"""Persistent SQLAlchemy model for Close outbox events."""

from __future__ import annotations

import uuid
from datetime import datetime
from enum import StrEnum

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    Index,
    Integer,
    String,
    Text,
    UniqueConstraint,
    func,
    text,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import Mapped, mapped_column

from app.database.base import Base


class CloseOutboxStatus(StrEnum):
    """Define the delivery states of one Close outbox event."""

    PENDING = "pending"
    DELIVERED = "delivered"
    FAILED = "failed"


class CloseOutboxEvent(Base):
    """Store one immutable Close webhook body and its delivery state.

    The table deliberately has no foreign keys: the body is a complete copy of
    the order and payment facts, and the portfolio runtime reset must keep its
    exact foreign-key graph.
    """

    __tablename__ = "close_outbox_events"

    id: Mapped[uuid.UUID] = mapped_column(
        UUID(as_uuid=True), primary_key=True, nullable=False
    )
    payment_id: Mapped[uuid.UUID] = mapped_column(UUID(as_uuid=True), nullable=False)
    event_type: Mapped[str] = mapped_column(String(32), nullable=False)
    body: Mapped[str] = mapped_column(Text, nullable=False)
    status: Mapped[str] = mapped_column(
        String(16),
        default=CloseOutboxStatus.PENDING.value,
        server_default=text("'pending'"),
        nullable=False,
    )
    attempts: Mapped[int] = mapped_column(
        Integer, default=0, server_default=text("0"), nullable=False
    )
    next_attempt_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    last_attempt_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )
    last_http_status: Mapped[int | None] = mapped_column(Integer, nullable=True)
    last_error_code: Mapped[str | None] = mapped_column(String(64), nullable=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now(), nullable=False
    )
    delivered_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True), nullable=True
    )

    __table_args__ = (
        CheckConstraint(
            "event_type IN ('payment.succeeded')",
            name="event_type_allowed",
        ),
        CheckConstraint(
            "status IN ('pending', 'delivered', 'failed')",
            name="status_allowed",
        ),
        CheckConstraint("attempts >= 0", name="attempts_nonnegative"),
        CheckConstraint("char_length(body) > 0", name="body_not_empty"),
        CheckConstraint(
            "(status = 'delivered' AND delivered_at IS NOT NULL) OR "
            "(status IN ('pending', 'failed') AND delivered_at IS NULL)",
            name="delivered_at_status_consistent",
        ),
        CheckConstraint(
            "last_http_status IS NULL OR last_http_status BETWEEN 100 AND 599",
            name="last_http_status_range",
        ),
        UniqueConstraint("payment_id", name="uq_close_outbox_events_payment_id"),
        Index(
            "ix_close_outbox_events_pending_next_attempt_at",
            "next_attempt_at",
            postgresql_where=text("status = 'pending'"),
        ),
        Index(
            "ix_close_outbox_events_last_attempt_at",
            "last_attempt_at",
            postgresql_where=text("last_error_code IS NOT NULL"),
        ),
    )
