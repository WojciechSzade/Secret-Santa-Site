from collections.abc import Generator

import pytest
from pydantic import PostgresDsn
from testcontainers.community.postgres import PostgresContainer

from app.config import Settings

POSTGRES_IMAGE = "postgres:18-alpine"


@pytest.fixture(scope="session")
def postgres_url() -> Generator[str]:
    """A throwaway PostgreSQL in Docker, shared by all integration tests."""
    with PostgresContainer(POSTGRES_IMAGE, driver="asyncpg") as postgres:
        yield postgres.get_connection_url()


@pytest.fixture
def settings(postgres_url: str) -> Settings:
    """Overrides the unit-test settings: integration tests talk to the real database."""
    return Settings(database_url=PostgresDsn(postgres_url))
