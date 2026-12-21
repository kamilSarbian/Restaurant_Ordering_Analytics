"""Administrator read schemas for the Close outbox delivery summary."""

from __future__ import annotations

from typing import Literal

from pydantic import AwareDatetime, BaseModel, ConfigDict, Field


class CloseOutboxRecentError(BaseModel):
    """Describe one recent delivery problem without event content."""

    status: Literal["pending", "failed"]
    error_code: str
    http_status: int | None
    attempts: int = Field(ge=0)
    last_attempt_at: AwareDatetime | None

    model_config = ConfigDict(extra="forbid")


class CloseOutboxSummaryResponse(BaseModel):
    """Aggregate Close delivery state for the administrator panel."""

    integration_enabled: bool
    pending: int = Field(ge=0)
    delivered: int = Field(ge=0)
    failed: int = Field(ge=0)
    last_delivered_at: AwareDatetime | None
    recent_errors: list[CloseOutboxRecentError]

    model_config = ConfigDict(extra="forbid")
