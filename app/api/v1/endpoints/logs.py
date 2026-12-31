import logging
from fastapi import APIRouter, HTTPException
from sqlalchemy.exc import IntegrityError

from app.api.v1.dependencies import SessionDependency
from app.repositories.log import get_log_by_id, add_organisation, add_user
from app.schemas.log_schema import (
    LogEventResponse,
    OrganizationSignup,
    OrganizationSignupResponse,
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

router = APIRouter(prefix="/log", tags=["sources"])
db_router = APIRouter()
register_router = APIRouter(prefix="/register")


@db_router.get("/health")
async def check_db_connection(session: SessionDependency):
    logger.info("Checking database connection")
    result = await asyncio.wait_for(session.execute(text("SELECT 1")), timeout=10)
    db_value = result.scalar()
    return {"db_connected": db_value}


@router.get("/{log_id}", response_model=LogEventResponse)
async def read_log(log_id: int, session: SessionDependency):
    logger.info("Searching log_event id")
    log = await get_log_by_id(session, log_id)
    if log is None:
        raise HTTPException(status_code=404, detail="Log not found")
    return log


@register_router.post("", response_model=OrganizationSignupResponse, status_code=201)
async def create_organisation(data: OrganizationSignup, session: SessionDependency):
    try:
        async with session.begin():
            organisation = await add_organisation(session, data.organisation_name)
            user = await add_user(session, data.user_email, organisation.id)
    except IntegrityError:
        raise HTTPException(status_code=409, detail="Organisation name is already taken")
    return OrganizationSignupResponse(
        organisation_id=organisation.id,
        user_id=user.id,
        organisation_name=organisation.name,
    )
