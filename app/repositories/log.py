from sqlalchemy.ext.asyncio import AsyncSession
from app.models.log_model import LogEvent


async def get_log_by_id(session: AsyncSession, log_event_id: int) -> LogEvent | None:
    return await session.get(LogEvent, log_event_id)
