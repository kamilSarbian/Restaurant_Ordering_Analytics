"""Background delivery of Close outbox events with bounded retries."""

from __future__ import annotations

import json
import logging
import threading
from collections.abc import Callable
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from email.message import Message
from enum import StrEnum
from http.client import HTTPException as HttpClientException
from typing import Protocol
from urllib.error import HTTPError, URLError
from urllib.request import HTTPRedirectHandler, Request, build_opener
from uuid import UUID

from sqlalchemy import select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker

from app.close_outbox.config import CloseIntegrationConfig
from app.close_outbox.models import CloseOutboxEvent, CloseOutboxStatus
from app.close_outbox.signing import (
    SIGNATURE_HEADER,
    TIMESTAMP_HEADER,
    sign_close_webhook,
)

REQUEST_TIMEOUT_SECONDS = 70.0
LEASE_MARGIN_SECONDS = 60.0
POLL_INTERVAL_SECONDS = 60.0
BATCH_SIZE = 10
RETRY_BASE_DELAY = timedelta(seconds=30)
RETRY_MAX_DELAY = timedelta(hours=1)
RETRY_WINDOW = timedelta(days=7)
MAX_RESPONSE_BYTES = 4096
STOP_JOIN_TIMEOUT_SECONDS = 5.0
ERROR_TIMEOUT = "timeout"
ERROR_NETWORK = "network_error"
ERROR_RETRY_WINDOW_EXPIRED = "retry_window_expired"
CLOSE_ERROR_PAYMENT_ALREADY_RECORDED = "payment_already_recorded"
CLOSE_ERROR_REGISTER_CAPACITY_REACHED = "register_capacity_reached"
CLOSE_ERROR_EVENT_PAYLOAD_MISMATCH = "event_payload_mismatch"
CLOSE_STATUS_DUPLICATE_IGNORED = "duplicate_ignored"
_KNOWN_CONFLICT_CODES = frozenset(
    {
        CLOSE_ERROR_PAYMENT_ALREADY_RECORDED,
        CLOSE_ERROR_REGISTER_CAPACITY_REACHED,
        CLOSE_ERROR_EVENT_PAYLOAD_MISMATCH,
    }
)
LOGGER = logging.getLogger(__name__)


class DeliveryOutcome(StrEnum):
    """Classify one delivery attempt."""

    DELIVERED = "delivered"
    RETRY = "retry"
    FAILED = "failed"


@dataclass(frozen=True)
class CloseHttpResponse:
    """Hold the status and a bounded prefix of one Close response body."""

    status: int
    body: bytes


@dataclass(frozen=True)
class DeliveryResult:
    """Describe the classified result of one delivery attempt."""

    outcome: DeliveryOutcome
    http_status: int | None
    error_code: str | None


class CloseTransportTimeoutError(Exception):
    """Indicate that Close did not answer within the request timeout."""


class CloseTransportNetworkError(Exception):
    """Indicate that the request could not reach Close."""


class CloseWebhookTransport(Protocol):
    """Send one signed webhook request and return the raw HTTP outcome."""

    def post(
        self,
        url: str,
        *,
        body: bytes,
        headers: dict[str, str],
        timeout_seconds: float,
    ) -> CloseHttpResponse:
        """Post one body or raise a transport timeout or network error."""


class _RejectRedirects(HTTPRedirectHandler):
    def redirect_request(
        self,
        req: Request,
        fp: object,
        code: int,
        msg: str,
        headers: Message,
        newurl: str,
    ) -> None:
        return None


class UrllibCloseWebhookTransport:
    """Deliver Close webhooks with the standard library and no redirects."""

    def post(
        self,
        url: str,
        *,
        body: bytes,
        headers: dict[str, str],
        timeout_seconds: float,
    ) -> CloseHttpResponse:
        """Post one body and return the status with a bounded response prefix.

        Raises:
            CloseTransportTimeoutError: If Close does not answer in time.
            CloseTransportNetworkError: If the request cannot reach Close.
        """
        request = Request(url, data=body, headers=headers, method="POST")
        try:
            with build_opener(_RejectRedirects()).open(
                request,
                timeout=timeout_seconds,
            ) as response:
                return CloseHttpResponse(
                    status=response.status,
                    body=response.read(MAX_RESPONSE_BYTES),
                )
        except HTTPError as error:
            try:
                error_body = error.read(MAX_RESPONSE_BYTES)
            except (OSError, HttpClientException, ValueError):
                error_body = b""
            finally:
                error.close()
            return CloseHttpResponse(status=error.code, body=error_body)
        except TimeoutError:
            raise CloseTransportTimeoutError from None
        except URLError as error:
            if isinstance(error.reason, TimeoutError):
                raise CloseTransportTimeoutError from None
            raise CloseTransportNetworkError from None
        except (HttpClientException, OSError, ValueError):
            raise CloseTransportNetworkError from None


def classify_close_response(response: CloseHttpResponse) -> DeliveryResult:
    """Map one Close HTTP response to delivered, retry or failed.

    Only allowlisted Close codes are kept; response text is never stored.
    """
    status = response.status
    close_code = _close_response_code(response.body)
    if status == 201:
        return DeliveryResult(DeliveryOutcome.DELIVERED, status, None)
    if status == 200:
        if close_code == CLOSE_STATUS_DUPLICATE_IGNORED:
            return DeliveryResult(DeliveryOutcome.DELIVERED, status, None)
        return DeliveryResult(DeliveryOutcome.FAILED, status, "http_200_unexpected")
    if status == 409:
        if close_code == CLOSE_ERROR_PAYMENT_ALREADY_RECORDED:
            return DeliveryResult(DeliveryOutcome.DELIVERED, status, close_code)
        if close_code == CLOSE_ERROR_REGISTER_CAPACITY_REACHED:
            return DeliveryResult(DeliveryOutcome.RETRY, status, close_code)
        if close_code == CLOSE_ERROR_EVENT_PAYLOAD_MISMATCH:
            return DeliveryResult(DeliveryOutcome.FAILED, status, close_code)
        return DeliveryResult(DeliveryOutcome.FAILED, status, "http_409")
    if status == 429 or 500 <= status <= 599:
        return DeliveryResult(DeliveryOutcome.RETRY, status, f"http_{status}")
    if 100 <= status <= 599:
        return DeliveryResult(DeliveryOutcome.FAILED, status, f"http_{status}")
    return DeliveryResult(DeliveryOutcome.FAILED, None, "http_invalid_status")


def retry_delay(attempts: int) -> timedelta:
    """Return the exponential retry delay after ``attempts`` attempts, capped at 1 h."""
    exponent = max(attempts, 1) - 1
    if exponent >= 32:
        return RETRY_MAX_DELAY
    return min(RETRY_BASE_DELAY * (2**exponent), RETRY_MAX_DELAY)


def utc_now() -> datetime:
    """Return the current timezone-aware UTC time."""
    return datetime.now(UTC)


@dataclass(frozen=True)
class _ClaimedEvent:
    id: UUID
    body: str
    attempts: int
    created_at: datetime


class CloseOutboxDispatcher:
    """Claim due outbox events, sign them and deliver them outside DB locks."""

    def __init__(
        self,
        *,
        session_factory: sessionmaker[Session],
        config: CloseIntegrationConfig,
        transport: CloseWebhookTransport | None = None,
        now_provider: Callable[[], datetime] = utc_now,
        batch_size: int = BATCH_SIZE,
        poll_interval_seconds: float = POLL_INTERVAL_SECONDS,
        request_timeout_seconds: float = REQUEST_TIMEOUT_SECONDS,
    ) -> None:
        """Create a dispatcher for one enabled Close integration.

        Raises:
            ValueError: If the integration is disabled or incomplete.
        """
        if (
            not config.enabled
            or config.webhook_url is None
            or config.webhook_secret is None
        ):
            raise ValueError("Close dispatcher requires an enabled integration")
        if batch_size < 1:
            raise ValueError("Close dispatcher batch size must be positive")
        self._session_factory = session_factory
        self._url = config.webhook_url
        self._secret = config.webhook_secret
        self._transport = transport or UrllibCloseWebhookTransport()
        self._now = now_provider
        self._batch_size = batch_size
        self._poll_interval_seconds = poll_interval_seconds
        self._request_timeout_seconds = request_timeout_seconds
        self._lease = timedelta(seconds=request_timeout_seconds + LEASE_MARGIN_SECONDS)
        self._wake_event = threading.Event()
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None

    def __repr__(self) -> str:
        """Describe the dispatcher without the endpoint secret."""
        return "CloseOutboxDispatcher()"

    @property
    def is_running(self) -> bool:
        """Return whether the background thread is alive."""
        return self._thread is not None and self._thread.is_alive()

    def wake(self) -> None:
        """Ask the background loop to look for due events now."""
        self._wake_event.set()

    def start(self) -> None:
        """Start the background delivery thread once."""
        if self._thread is not None:
            raise RuntimeError("Close dispatcher was already started")
        self._stop_event.clear()
        self._thread = threading.Thread(
            target=self._run,
            name="close-outbox-dispatcher",
            daemon=True,
        )
        self._thread.start()

    def stop(self, timeout_seconds: float = STOP_JOIN_TIMEOUT_SECONDS) -> bool:
        """Stop the loop and wait briefly for it to finish.

        An in-flight request is not interrupted; its lease expires and the event
        is retried with the same body, which Close deduplicates.

        Returns:
            ``True`` when the thread stopped within the timeout.
        """
        self._stop_event.set()
        self._wake_event.set()
        thread = self._thread
        if thread is None:
            return True
        thread.join(timeout_seconds)
        stopped = not thread.is_alive()
        if not stopped:
            LOGGER.warning("Close outbox dispatcher did not stop within the timeout")
        return stopped

    def run_once(self) -> int:
        """Deliver up to one batch of due events.

        Returns:
            The number of claimed delivery attempts.
        """
        processed = 0
        while processed < self._batch_size and not self._stop_event.is_set():
            claimed = self._claim_next()
            if claimed is None:
                break
            result = self._deliver(claimed)
            self._record_result(claimed, result)
            processed += 1
        return processed

    def _run(self) -> None:
        while not self._stop_event.is_set():
            try:
                processed = self.run_once()
            except SQLAlchemyError:
                LOGGER.warning("Close outbox dispatch cycle failed: reason=database")
                processed = 0
            if self._stop_event.is_set():
                break
            if processed >= self._batch_size:
                continue
            self._wake_event.wait(self._poll_interval_seconds)
            self._wake_event.clear()

    def _claim_next(self) -> _ClaimedEvent | None:
        now = self._now()
        with self._session_factory() as session, session.begin():
            event = session.scalars(
                select(CloseOutboxEvent)
                .where(
                    CloseOutboxEvent.status == CloseOutboxStatus.PENDING.value,
                    CloseOutboxEvent.next_attempt_at <= now,
                )
                .order_by(
                    CloseOutboxEvent.next_attempt_at.asc(),
                    CloseOutboxEvent.created_at.asc(),
                    CloseOutboxEvent.id.asc(),
                )
                .limit(1)
                .with_for_update(skip_locked=True)
            ).first()
            if event is None:
                return None
            event.attempts += 1
            event.last_attempt_at = now
            event.next_attempt_at = now + self._lease
            return _ClaimedEvent(
                id=event.id,
                body=event.body,
                attempts=event.attempts,
                created_at=event.created_at,
            )

    def _deliver(self, claimed: _ClaimedEvent) -> DeliveryResult:
        body = claimed.body.encode("utf-8")
        timestamp = int(self._now().timestamp())
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "Nordic-Hearth-close-outbox/1.0",
            TIMESTAMP_HEADER: str(timestamp),
            SIGNATURE_HEADER: sign_close_webhook(
                self._secret.get_secret_value(), timestamp, body
            ),
        }
        try:
            response = self._transport.post(
                self._url,
                body=body,
                headers=headers,
                timeout_seconds=self._request_timeout_seconds,
            )
        except CloseTransportTimeoutError:
            return DeliveryResult(DeliveryOutcome.RETRY, None, ERROR_TIMEOUT)
        except CloseTransportNetworkError:
            return DeliveryResult(DeliveryOutcome.RETRY, None, ERROR_NETWORK)
        return classify_close_response(response)

    def _record_result(self, claimed: _ClaimedEvent, result: DeliveryResult) -> None:
        now = self._now()
        values: dict[str, object] = {
            "last_http_status": result.http_status,
            "last_error_code": result.error_code,
        }
        if result.outcome is DeliveryOutcome.DELIVERED:
            values["status"] = CloseOutboxStatus.DELIVERED.value
            values["delivered_at"] = now
            values["last_error_code"] = None
        elif result.outcome is DeliveryOutcome.FAILED:
            values["status"] = CloseOutboxStatus.FAILED.value
        else:
            next_attempt_at = now + retry_delay(claimed.attempts)
            if next_attempt_at - claimed.created_at > RETRY_WINDOW:
                values["status"] = CloseOutboxStatus.FAILED.value
                values["last_error_code"] = ERROR_RETRY_WINDOW_EXPIRED
            else:
                values["next_attempt_at"] = next_attempt_at
        with self._session_factory() as session, session.begin():
            updated = session.execute(
                update(CloseOutboxEvent)
                .where(
                    CloseOutboxEvent.id == claimed.id,
                    CloseOutboxEvent.status == CloseOutboxStatus.PENDING.value,
                    CloseOutboxEvent.attempts == claimed.attempts,
                )
                .values(**values)
            ).rowcount
        outcome_code = result.error_code or "none"
        if updated != 1:
            LOGGER.warning("Close outbox result discarded: reason=claim_lost")
        elif values.get("status") == CloseOutboxStatus.FAILED.value:
            LOGGER.warning(
                "Close outbox event failed: code=%s attempts=%s",
                values["last_error_code"],
                claimed.attempts,
            )
        elif result.outcome is DeliveryOutcome.RETRY:
            LOGGER.info(
                "Close outbox delivery will retry: code=%s attempts=%s",
                outcome_code,
                claimed.attempts,
            )
        else:
            LOGGER.info("Close outbox event delivered: attempts=%s", claimed.attempts)


def _close_response_code(body: bytes) -> str | None:
    """Return an allowlisted Close ``error_code`` or ``status`` value, if present."""
    try:
        document = json.loads(body.decode("utf-8"))
    except (UnicodeDecodeError, ValueError, RecursionError):
        return None
    if not isinstance(document, dict):
        return None
    for key in ("error_code", "status"):
        value = document.get(key)
        if value in _KNOWN_CONFLICT_CODES or value == CLOSE_STATUS_DUPLICATE_IGNORED:
            return str(value)
    return None
