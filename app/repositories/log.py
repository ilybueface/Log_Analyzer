from sqlalchemy.ext.asyncio import AsyncSession
from app.models.log_model import LogEvent, Organisation, User


async def get_log_by_id(session: AsyncSession, log_event_id: int) -> LogEvent | None:
    return await session.get(LogEvent, log_event_id)


async def add_organisation(session: AsyncSession, name: str) -> Organisation:
    org = Organisation(name=name)
    session.add(org)
    await session.flush()
    return org


async def add_user(session: AsyncSession, email: str, organisation_id: int) -> User:
    user = User(organisation_id=organisation_id, email=email)
    session.add(user)
    await session.flush()
    return user
