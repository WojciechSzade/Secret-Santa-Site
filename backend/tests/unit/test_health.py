"""/api/health with the database session replaced by fakes."""

import asyncio

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from sqlalchemy.exc import OperationalError

from app.db import get_session


class HealthySession:
    async def execute(self, *_: object) -> None:
        return None


class FailingSession:
    async def execute(self, *_: object) -> None:
        raise OperationalError("SELECT 1", None, ConnectionRefusedError())


class HangingSession:
    async def execute(self, *_: object) -> None:
        await asyncio.sleep(10)


def test_reports_ok_when_database_responds(app: FastAPI) -> None:
    app.dependency_overrides[get_session] = HealthySession

    with TestClient(app) as client:
        response = client.get("/api/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok"}


@pytest.mark.parametrize("session", [FailingSession, HangingSession], ids=["error", "timeout"])
def test_reports_unavailable_when_database_does_not_respond(
    app: FastAPI, session: type[FailingSession | HangingSession]
) -> None:
    app.dependency_overrides[get_session] = session

    with TestClient(app) as client:
        response = client.get("/api/health")

    assert response.status_code == 503
    assert response.json() == {"status": "unavailable", "database": "unavailable"}
