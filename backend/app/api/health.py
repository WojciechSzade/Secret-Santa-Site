import asyncio
import logging
from enum import StrEnum

from fastapi import APIRouter, Response, status
from pydantic import BaseModel
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError

from app.config import SettingsDep
from app.db import SessionDep

logger = logging.getLogger(__name__)

router = APIRouter(tags=["health"])


class ComponentStatus(StrEnum):
    OK = "ok"
    UNAVAILABLE = "unavailable"


class HealthResponse(BaseModel):
    status: ComponentStatus
    database: ComponentStatus


@router.get(
    "/health",
    responses={status.HTTP_503_SERVICE_UNAVAILABLE: {"model": HealthResponse}},
)
async def health(
    session: SessionDep,
    settings: SettingsDep,
    response: Response,
) -> HealthResponse:
    """Report whether the API is up and can reach the database."""
    try:
        async with asyncio.timeout(settings.db_health_timeout_seconds):
            await session.execute(text("SELECT 1"))
    except SQLAlchemyError, OSError, TimeoutError:
        logger.warning("Database health check failed", exc_info=True)
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE
        return HealthResponse(
            status=ComponentStatus.UNAVAILABLE, database=ComponentStatus.UNAVAILABLE
        )
    return HealthResponse(status=ComponentStatus.OK, database=ComponentStatus.OK)
