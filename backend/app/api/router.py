from fastapi import APIRouter

from app.api.routes.comparisons import router as comparison_router
from app.api.routes.health import router as health_router
from app.api.routes.personas import router as personas_router
from app.api.routes.uploads import router as uploads_router

api_router = APIRouter()
api_router.include_router(health_router)
api_router.include_router(uploads_router)
api_router.include_router(personas_router)
api_router.include_router(comparison_router)
