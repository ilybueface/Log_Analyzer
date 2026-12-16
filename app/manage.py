from fastapi import FastAPI
from app.api.v1.endpoints.logs import router, db_router
from app.core.config import settings

app = FastAPI()

app.include_router(router)
app.include_router(db_router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "manage:app",
        host=settings.host,
        port=settings.port,
        reload=settings.reload,
    )
