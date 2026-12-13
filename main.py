from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from app.api.router import router
from app.db.session import engine


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.connect() as conn:
        await conn.execute(text("SELECT 1"))
    yield
    await engine.dispose()


app = FastAPI(
    title="TudoSudo",
    version="2.2.8",
    description="Self-hosted сервис управления домашним сервером",
    lifespan=lifespan,
)

app.include_router(router)