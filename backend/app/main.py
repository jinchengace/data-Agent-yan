from contextlib import asynccontextmanager

from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from app.api.routes.router import api_router
from app.core.clients import close_clients
from app.core.config import settings
from app.core.database import close_pools


@asynccontextmanager
async def lifespan(_: FastAPI):
    # yield 前面存放 fastapi启动时的一些耗时操作
    yield
    # yield 后面存放关闭fastapi时的一些操作
    await close_clients()
    await close_pools()


def create_app() -> FastAPI:
    application = FastAPI(
        title="Text2SQL2BI",
        version="0.1.0",
        lifespan=lifespan,
    )
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    application.include_router(
        api_router,
        prefix=settings.API_PREFIX,
    )

    @application.get("/")
    async def root() -> dict:
        return {
            "name": "Text2SQL2BI",
            "docs": "/docs",
            "health": f"{settings.API_PREFIX}/health",
        }

    return application


app = create_app()