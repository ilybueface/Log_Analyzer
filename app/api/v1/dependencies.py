from typing import Annotated, AsyncGenerator
from fastapi import Depends
from app.core.config import Settings, settings
from app.core.database import AsyncSessionLocal
from sqlalchemy.ext.asyncio import AsyncSession


def get_settings() -> Settings:
    return settings


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session


SettingsDependency = Annotated[Settings, Depends(get_settings)]
SessionDependency = Annotated[AsyncSession, Depends(get_session)]
