from fastapi import APIRouter

from backend.app.api.v1.endpoints import users

from backend.app.api.v1.endpoints import attendance, auth

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(
    attendance.router, prefix="/attendance", tags=["attendance"]
)