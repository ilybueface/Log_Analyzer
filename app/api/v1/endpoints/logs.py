import logging
import asyncio
from sqlalchemy import text
from fastapi import APIRouter, HTTPException
from sqlalchemy.exc import (
    OperationalError,
    TimeoutError as SQLAlchemyTimeoutError,
)
from app.api.v1.dependencies import SessionDependency

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/performance", tags=["sources"])
db_router = APIRouter()


@db_router.get("/health")
async def check_db_connection(session: SessionDependency):
    logger.info("Checking database connection")
    try:
        result = await asyncio.wait_for(session.execute(text("SELECT 1")), timeout=10)
        db_value = result.scalar()
        return {"db_connected": db_value}
    except OperationalError:
        logger.exception("Healthcheck failed due to DB operational error")
        raise HTTPException(
            status_code=503,
            detail="The database is temporarily unavailable. Please try your request again later.",
        )
    except (asyncio.TimeoutError, SQLAlchemyTimeoutError):
        logger.exception("Healthcheck failed due to timeout")
        raise HTTPException(
            status_code=504,
            detail="The service took too long to respond. Please try your request again later.",
        )
    except OSError:
        logger.exception(
            "Healthcheck failed due to network error"
        )
        raise HTTPException(
            status_code=503,
            detail="Service temporarily unavailable due to a network error. Please try again later.",
        )
