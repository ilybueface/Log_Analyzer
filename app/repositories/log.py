from app.models.log_model import LogEvent


async def get_log_by_id(session, log_event_id: int):
    return await session.get(LogEvent, log_event_id)
