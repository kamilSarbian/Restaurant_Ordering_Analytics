"""Trusted runtime configuration of the Nordic Hearth Close integration."""

from __future__ import annotations

from dataclasses import dataclass, field

from pydantic import SecretStr

from app.core.config import Settings


@dataclass(frozen=True)
class CloseIntegrationConfig:
    """Hold the validated Close integration switch, endpoint and signing secret."""

    enabled: bool
    webhook_url: str | None = None
    webhook_secret: SecretStr | None = field(default=None, repr=False)

    @classmethod
    def from_settings(cls, settings: Settings) -> CloseIntegrationConfig:
        """Build the runtime configuration from already validated settings."""
        if not settings.close_integration_enabled:
            return cls(enabled=False)
        return cls(
            enabled=True,
            webhook_url=settings.close_webhook_url,
            webhook_secret=settings.close_webhook_secret,
        )


DISABLED_CLOSE_INTEGRATION = CloseIntegrationConfig(enabled=False)
