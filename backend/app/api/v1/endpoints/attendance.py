from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.core.dependencies import get_current_user, get_db
from backend.app.models.user import User
from backend.app.schemas.attendance import AttendanceCreate, AttendanceRead
from backend.app.services.attendance_service import (
    check_in,
    check_out,
    list_attendance,
)

router = APIRouter()


@router.post("/check-in", response_model=AttendanceRead)
async def check_in_endpoint(
    payload: AttendanceCreate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    try:
        return await check_in(db, user_id=current_user.id, check_in=payload.check_in)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)
        ) from exc


@router.post("/check-out", response_model=AttendanceRead)
async def check_out_endpoint(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    try:
        return await check_out(db, user_id=current_user.id)
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)
        ) from exc


@router.get("", response_model=list[AttendanceRead])
async def list_attendance_endpoint(
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await list_attendance(db, user_id=current_user.id)