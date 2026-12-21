"""HMAC signing of Close webhook deliveries."""

from __future__ import annotations

import hashlib
import hmac

TIMESTAMP_HEADER = "X-NH-Timestamp"
SIGNATURE_HEADER = "X-NH-Signature"
SIGNATURE_PREFIX = "sha256="


def sign_close_webhook(secret: str, timestamp: int, body: bytes) -> str:
    """Return ``sha256=<hex>`` over ``timestamp + "." + body`` with the shared secret.

    Args:
        secret: Shared register webhook secret.
        timestamp: Unix seconds sent in ``X-NH-Timestamp``.
        body: Exact raw request body bytes.

    Returns:
        The ``X-NH-Signature`` header value.
    """
    message = str(timestamp).encode("ascii") + b"." + body
    digest = hmac.new(secret.encode("utf-8"), message, hashlib.sha256).hexdigest()
    return SIGNATURE_PREFIX + digest
