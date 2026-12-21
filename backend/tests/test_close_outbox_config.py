"""Configuration, signing and classification tests for the Close outbox."""

from __future__ import annotations

import hashlib
import hmac
import os
import subprocess
import sys
from pathlib import Path

import pytest
from pydantic import SecretStr, ValidationError

from app.close_outbox.config import CloseIntegrationConfig
from app.close_outbox.dispatcher import (
    CloseHttpResponse,
    CloseOutboxDispatcher,
    DeliveryOutcome,
    classify_close_response,
)
from app.close_outbox.signing import sign_close_webhook
from app.core.config import Settings
from tests.test_production_config import production_settings

BACKEND_ROOT = Path(__file__).resolve().parents[1]
SECRET_MARKER = "close-secret-marker-" + "q" * 20
SHORT_SECRET = "close-short-secret-marker"
CLOSE_URL = "https://close.example.test/webhooks/registers/NH-WEB-1/payments"


def _settings(**overrides: object) -> Settings:
    values: dict[str, object] = {"_env_file": None}
    values.update(overrides)
    return Settings(**values)


def test_integration_is_disabled_by_default() -> None:
    """Keep the integration off unless explicitly enabled."""
    settings = _settings()
    assert settings.close_integration_enabled is False
    assert CloseIntegrationConfig.from_settings(settings) == CloseIntegrationConfig(
        enabled=False
    )


@pytest.mark.parametrize(
    ("overrides", "message"),
    [
        ({"close_webhook_secret": SECRET_MARKER}, "CLOSE_WEBHOOK_URL"),
        ({"close_webhook_url": CLOSE_URL}, "CLOSE_WEBHOOK_SECRET"),
        (
            {"close_webhook_url": CLOSE_URL, "close_webhook_secret": SHORT_SECRET},
            "at least 32 characters",
        ),
        (
            {"close_webhook_url": CLOSE_URL, "close_webhook_secret": " " * 40},
            "must not be blank",
        ),
        (
            {
                "close_webhook_url": "ftp://close.example.test/x",
                "close_webhook_secret": SECRET_MARKER,
            },
            "absolute credential-free URL",
        ),
        (
            {
                "close_webhook_url": "https://user:pass@close.example.test/x",
                "close_webhook_secret": SECRET_MARKER,
            },
            "absolute credential-free URL",
        ),
    ],
)
def test_enabled_integration_requires_complete_safe_configuration(
    overrides: dict[str, object],
    message: str,
) -> None:
    """Reject incomplete or unsafe enabled configuration without echoing secrets."""
    with pytest.raises(ValidationError, match=message) as exc_info:
        _settings(close_integration_enabled=True, **overrides)
    rendered = str(exc_info.value)
    assert SECRET_MARKER not in rendered
    assert SHORT_SECRET not in rendered


def test_production_rejects_plain_http_close_url() -> None:
    """Require HTTPS for the Close endpoint in production."""
    with pytest.raises(ValidationError, match="must use HTTPS") as exc_info:
        production_settings(
            {
                "close_integration_enabled": True,
                "close_webhook_url": "http://close.example.test/webhooks/x",
                "close_webhook_secret": SECRET_MARKER,
            }
        )
    assert SECRET_MARKER not in str(exc_info.value)


def test_production_accepts_https_close_configuration_without_exposing_secret() -> None:
    """Accept the deployed shape and never render the secret."""
    settings = production_settings(
        {
            "close_integration_enabled": "true",
            "close_webhook_url": CLOSE_URL,
            "close_webhook_secret": SECRET_MARKER,
        }
    )
    config = CloseIntegrationConfig.from_settings(settings)

    assert config.enabled is True
    assert config.webhook_url == CLOSE_URL
    assert SECRET_MARKER not in repr(settings)
    assert SECRET_MARKER not in str(settings)
    assert SECRET_MARKER not in repr(config)


def test_non_production_allows_local_http_for_tests() -> None:
    """Allow a local HTTP fake server outside production."""
    settings = _settings(
        close_integration_enabled=True,
        close_webhook_url="http://127.0.0.1:8080/webhooks/registers/NH-WEB-1/payments",
        close_webhook_secret=SECRET_MARKER,
    )
    assert CloseIntegrationConfig.from_settings(settings).enabled is True


@pytest.mark.parametrize("value", ["yes", "1", "TRUE", "on"])
def test_switch_accepts_only_exact_booleans(value: str) -> None:
    """Reject ambiguous switch values at the deployment boundary."""
    with pytest.raises(ValidationError):
        _settings(close_integration_enabled=value)


@pytest.mark.parametrize(
    ("environment", "expected_marker"),
    [
        ({"CLOSE_WEBHOOK_URL": CLOSE_URL}, "CLOSE_WEBHOOK_SECRET"),
        (
            {"CLOSE_WEBHOOK_URL": CLOSE_URL, "CLOSE_WEBHOOK_SECRET": SHORT_SECRET},
            "at least 32 characters",
        ),
        (
            {
                "APP_ENVIRONMENT": "production",
                "CLOSE_WEBHOOK_URL": "http://close.example.test/webhooks/x",
                "CLOSE_WEBHOOK_SECRET": SECRET_MARKER,
            },
            "must use HTTPS",
        ),
    ],
)
def test_application_does_not_start_with_invalid_enabled_integration(
    environment: dict[str, str],
    expected_marker: str,
) -> None:
    """Fail the import-time application factory before serving any request."""
    child_environment = {
        name: value
        for name, value in os.environ.items()
        if name.upper()
        in {"PATH", "PATHEXT", "SYSTEMROOT", "TEMP", "TMP", "WINDIR", "COMSPEC"}
    }
    child_environment.update(
        {
            "PYTHONPATH": str(BACKEND_ROOT),
            "CLOSE_INTEGRATION_ENABLED": "true",
            **environment,
        }
    )
    script = (
        "from app.core import config\n"
        "config.Settings.model_config['env_file'] = None\n"
        "import app.main\n"
    )
    completed = subprocess.run(
        [sys.executable, "-c", script],
        cwd=BACKEND_ROOT,
        env=child_environment,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=60,
        check=False,
    )

    assert completed.returncode != 0
    assert expected_marker in completed.stderr
    assert SECRET_MARKER not in completed.stdout + completed.stderr
    assert SHORT_SECRET not in completed.stdout + completed.stderr


def test_signature_matches_the_close_contract() -> None:
    """Sign ``timestamp + "." + raw body`` with HMAC-SHA256 as lowercase hex."""
    body = b'{"event_id":"x","name":"Kj\xc3\xb8ttkaker"}'
    expected = hmac.new(
        SECRET_MARKER.encode("utf-8"),
        b"1766312130." + body,
        hashlib.sha256,
    ).hexdigest()

    assert sign_close_webhook(SECRET_MARKER, 1766312130, body) == f"sha256={expected}"


@pytest.mark.parametrize(
    ("status", "body", "outcome", "code"),
    [
        (201, b'{"status":"recorded","transaction_id":"x"}', "delivered", None),
        (200, b'{"status":"duplicate_ignored"}', "delivered", None),
        (200, b"not json", "failed", "http_200_unexpected"),
        (
            409,
            b'{"error_code":"payment_already_recorded"}',
            "delivered",
            "payment_already_recorded",
        ),
        (
            409,
            b'{"error_code":"register_capacity_reached"}',
            "retry",
            "register_capacity_reached",
        ),
        (
            409,
            b'{"error_code":"event_payload_mismatch"}',
            "failed",
            "event_payload_mismatch",
        ),
        (409, b'{"error_code":"something_new"}', "failed", "http_409"),
        (409, b"<html>", "failed", "http_409"),
        (429, b"Too many requests, retry in 30 s", "retry", "http_429"),
        (500, b"", "retry", "http_500"),
        (502, b"", "retry", "http_502"),
        (400, b"", "failed", "http_400"),
        (401, b'{"error_code":"invalid_signature"}', "failed", "http_401"),
        (404, b"", "failed", "http_404"),
        (413, b"", "failed", "http_413"),
        (422, b'{"error_code":"unsupported_currency"}', "failed", "http_422"),
        (302, b"", "failed", "http_302"),
    ],
)
def test_close_responses_are_classified_with_short_codes(
    status: int,
    body: bytes,
    outcome: str,
    code: str | None,
) -> None:
    """Map Close responses to delivery outcomes without keeping response text."""
    result = classify_close_response(CloseHttpResponse(status=status, body=body))

    assert result.outcome is DeliveryOutcome(outcome)
    assert result.http_status == status
    assert result.error_code == code


def test_dispatcher_requires_enabled_integration_and_hides_secret() -> None:
    """Refuse a disabled configuration and keep the secret out of repr."""
    with pytest.raises(ValueError, match="enabled integration"):
        CloseOutboxDispatcher(
            session_factory=None,  # type: ignore[arg-type]
            config=CloseIntegrationConfig(enabled=False),
        )
    dispatcher = CloseOutboxDispatcher(
        session_factory=None,  # type: ignore[arg-type]
        config=CloseIntegrationConfig(
            enabled=True,
            webhook_url=CLOSE_URL,
            webhook_secret=SecretStr(SECRET_MARKER),
        ),
    )
    assert SECRET_MARKER not in repr(dispatcher)
    assert not dispatcher.is_running
    assert dispatcher.stop() is True
