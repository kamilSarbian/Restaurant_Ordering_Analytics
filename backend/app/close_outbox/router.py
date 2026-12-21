"""Authenticated administrator route for the Close outbox delivery summary."""

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy.orm import Session

from app.auth.dependencies import get_current_user, require_admin
from app.auth.models import User
from app.auth.schemas import AdminPrincipal
from app.close_outbox.config import CloseIntegrationConfig
from app.close_outbox.schemas import CloseOutboxSummaryResponse
from app.close_outbox.service import get_close_outbox_summary
from app.database.dependencies import get_db_session
from app.orders.admin_service import AdminOrderReadDeniedError

router = APIRouter(prefix="/api/v1/admin/close-outbox", tags=["admin-close-outbox"])
DatabaseSession = Annotated[Session, Depends(get_db_session)]
CurrentAdmin = Annotated[AdminPrincipal, Depends(require_admin)]
CurrentUser = Annotated[User, Depends(get_current_user)]
CLOSE_OUTBOX_FORBIDDEN_DETAIL = "Administrator reporting access is not allowed"


@router.get(
    "/summary",
    response_model=CloseOutboxSummaryResponse,
    summary="Get Close delivery summary",
    responses={
        401: {"description": "Invalid authentication credentials"},
        403: {"description": CLOSE_OUTBOX_FORBIDDEN_DETAIL},
    },
)
def get_close_outbox_summary_endpoint(
    request: Request,
    session: DatabaseSession,
    _admin: CurrentAdmin,
    current_user: CurrentUser,
) -> CloseOutboxSummaryResponse:
    """Return Close delivery counts and recent error codes without event content."""
    close_integration = getattr(request.app.state, "close_integration", None)
    try:
        return get_close_outbox_summary(
            session,
            current_user=current_user,
            portfolio_demo_mode=getattr(request.app.state, "portfolio_demo_mode", None),
            payment_provider=getattr(request.app.state, "payment_provider", None),
            integration_enabled=isinstance(close_integration, CloseIntegrationConfig)
            and close_integration.enabled,
        )
    except AdminOrderReadDeniedError as error:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=CLOSE_OUTBOX_FORBIDDEN_DETAIL,
        ) from error
