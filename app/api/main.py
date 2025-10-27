from fastapi import APIRouter

from .v1.routes import queries


api_router = APIRouter()

api_router.include_router(queries.router)
