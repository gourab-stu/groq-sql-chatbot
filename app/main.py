from fastapi import FastAPI

from .api.main import api_router
from .core.database import init_db


app = FastAPI()


@app.on_event("startup")
async def on_startup():
    await init_db()


app.include_router(api_router, prefix="/api/v1")
