"""Application-state helpers for the Close outbox dispatcher."""

from __future__ import annotations

from typing import Any

from app.close_outbox.dispatcher import CloseOutboxDispatcher


def wake_close_outbox_dispatcher(state: Any) -> None:
    """Wake the running dispatcher after a committed payment transaction, if any."""
    dispatcher = getattr(state, "close_outbox_dispatcher", None)
    if isinstance(dispatcher, CloseOutboxDispatcher):
        dispatcher.wake()
