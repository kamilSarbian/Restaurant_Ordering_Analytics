"""Create the Close transactional outbox.

Revision ID: 0010_create_close_outbox_events
Revises: 0009_add_portfolio_demo_origin_and_payment_provider
Create Date: 2026-12-21
"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision: str = "0010_create_close_outbox_events"
down_revision: str | Sequence[str] | None = (
    "0009_add_portfolio_demo_origin_and_payment_provider"
)
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def upgrade() -> None:
    """Create the Close outbox table without foreign keys."""
    op.create_table(
        "close_outbox_events",
        sa.Column("id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("payment_id", postgresql.UUID(as_uuid=True), nullable=False),
        sa.Column("event_type", sa.String(length=32), nullable=False),
        sa.Column("body", sa.Text(), nullable=False),
        sa.Column(
            "status",
            sa.String(length=16),
            server_default=sa.text("'pending'"),
            nullable=False,
        ),
        sa.Column(
            "attempts",
            sa.Integer(),
            server_default=sa.text("0"),
            nullable=False,
        ),
        sa.Column(
            "next_attempt_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column("last_attempt_at", sa.DateTime(timezone=True), nullable=True),
        sa.Column("last_http_status", sa.Integer(), nullable=True),
        sa.Column("last_error_code", sa.String(length=64), nullable=True),
        sa.Column(
            "created_at",
            sa.DateTime(timezone=True),
            server_default=sa.func.now(),
            nullable=False,
        ),
        sa.Column("delivered_at", sa.DateTime(timezone=True), nullable=True),
        sa.CheckConstraint(
            "event_type IN ('payment.succeeded')",
            name=op.f("ck_close_outbox_events_event_type_allowed"),
        ),
        sa.CheckConstraint(
            "status IN ('pending', 'delivered', 'failed')",
            name=op.f("ck_close_outbox_events_status_allowed"),
        ),
        sa.CheckConstraint(
            "attempts >= 0",
            name=op.f("ck_close_outbox_events_attempts_nonnegative"),
        ),
        sa.CheckConstraint(
            "char_length(body) > 0",
            name=op.f("ck_close_outbox_events_body_not_empty"),
        ),
        sa.CheckConstraint(
            "(status = 'delivered' AND delivered_at IS NOT NULL) OR "
            "(status IN ('pending', 'failed') AND delivered_at IS NULL)",
            name=op.f("ck_close_outbox_events_delivered_at_status_consistent"),
        ),
        sa.CheckConstraint(
            "last_http_status IS NULL OR last_http_status BETWEEN 100 AND 599",
            name=op.f("ck_close_outbox_events_last_http_status_range"),
        ),
        sa.PrimaryKeyConstraint("id", name="pk_close_outbox_events"),
        sa.UniqueConstraint(
            "payment_id",
            name="uq_close_outbox_events_payment_id",
        ),
    )
    op.create_index(
        "ix_close_outbox_events_pending_next_attempt_at",
        "close_outbox_events",
        ["next_attempt_at"],
        unique=False,
        postgresql_where=sa.text("status = 'pending'"),
    )
    op.create_index(
        "ix_close_outbox_events_last_attempt_at",
        "close_outbox_events",
        ["last_attempt_at"],
        unique=False,
        postgresql_where=sa.text("last_error_code IS NOT NULL"),
    )


def downgrade() -> None:
    """Remove the Close outbox table."""
    op.drop_index(
        "ix_close_outbox_events_last_attempt_at",
        table_name="close_outbox_events",
    )
    op.drop_index(
        "ix_close_outbox_events_pending_next_attempt_at",
        table_name="close_outbox_events",
    )
    op.drop_table("close_outbox_events")
