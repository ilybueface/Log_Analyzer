import asyncio
from fastapi import FastAPI
from app.api.v1.endpoints.logs import router, db_router, logger, register_router
from app.core.config import settings
from fastapi import Request
from fastapi.responses import JSONResponse
from sqlalchemy.exc import TimeoutError as SQLAlchemyTimeoutError, OperationalError

app = FastAPI()


@app.exception_handler(SQLAlchemyTimeoutError)
@app.exception_handler(asyncio.TimeoutError)
async def db_timeout_handler(request: Request, exc: Exception):
    logger.exception("Failed due to timeout")
    return JSONResponse(
        status_code=504,
        content={
            "detail": "The service took too long to respond. Please try your request again later."
        },
    )


@app.exception_handler(OSError)
@app.exception_handler(OperationalError)
async def db_unavailable_handler(request: Request, exc: Exception):
    logger.exception("Failed due to DB or network error")
    return JSONResponse(
        status_code=503,
        content={
            "detail": "The service is temporarily unavailable. Please try again later."
        },
    )


app.include_router(router)
app.include_router(db_router)
app.include_router(register_router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "manage:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
    )
