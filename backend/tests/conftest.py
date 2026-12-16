import pytest
from fastapi import FastAPI
from pydantic import PostgresDsn

from app.config import Settings, get_settings
from app.main import create_app


@pytest.fixture
def settings() -> Settings:
    """Unit-test settings. The engine connects lazily, so this database is never reached."""
    return Settings(
        database_url=PostgresDsn("postgresql+asyncpg://santa:santa@localhost:5432/santa"),
        db_health_timeout_seconds=0.05,
    )


@pytest.fixture
def app(settings: Settings) -> FastAPI:
    app = create_app()
    app.dependency_overrides[get_settings] = lambda: settings
    return app
