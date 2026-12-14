import logging
from sqlalchemy import text
from fastapi import APIRouter, HTTPException
from app.api.v1.dependencies import SessionDependency

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/performance", tags=["sources"])


@router.get("/db-check")
async def check_db_connection(session: SessionDependency):
    logger.info("Checking database connection")
    try:
        result = await session.execute(text("SELECT 1"))
        db_value = result.scalar()
        return {"db_connected": db_value}
    except ConnectionRefusedError as e:
        logger.error(f"Database check failed: {e}")
        raise HTTPException(
            status_code=503,
            detail="The database is temporarily unavailable. Please try your request again later.",
        )
