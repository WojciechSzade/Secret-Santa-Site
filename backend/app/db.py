from collections.abc import AsyncGenerator
from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.config import SettingsDep


async def get_engine(settings: SettingsDep) -> AsyncGenerator[AsyncEngine]:
    """One connection pool per application: created at startup, disposed at shutdown."""
    engine = create_async_engine(str(settings.database_url), pool_pre_ping=True)
    try:
        yield engine
    finally:
        await engine.dispose()


EngineDep = Annotated[AsyncEngine, Depends(get_engine, scope="lifespan")]


def get_sessionmaker(engine: EngineDep) -> async_sessionmaker[AsyncSession]:
    return async_sessionmaker(engine, expire_on_commit=False)


SessionmakerDep = Annotated[
    async_sessionmaker[AsyncSession], Depends(get_sessionmaker, scope="lifespan")
]


async def get_session(sessionmaker: SessionmakerDep) -> AsyncGenerator[AsyncSession]:
    """One session per request."""
    async with sessionmaker() as session:
        yield session


SessionDep = Annotated[AsyncSession, Depends(get_session)]
