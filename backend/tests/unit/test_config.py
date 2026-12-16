import pytest

from app.config import get_settings


def test_settings_are_read_from_the_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DATABASE_URL", "postgresql+asyncpg://user:secret@db.example:5432/santa")
    monkeypatch.setenv("DB_HEALTH_TIMEOUT_SECONDS", "5")

    settings = get_settings()

    assert settings.database_url.hosts()[0]["host"] == "db.example"
    assert settings.db_health_timeout_seconds == 5
