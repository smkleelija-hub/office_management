from datetime import datetime

from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.attendance import Attendance
from backend.app.repositories.attendance_repository import (
    create_attendance,
    find_open_attendance,
    get_attendance_list,
    update_attendance,
)


async def check_in(
    db: AsyncSession, user_id: int, check_in: datetime
) -> Attendance:
    return await create_attendance(db, user_id=user_id, check_in=check_in)


async def check_out(db: AsyncSession, user_id: int) -> Attendance:
    record = await find_open_attendance(db, user_id=user_id)
    if record is None:
        raise ValueError("No open attendance record found")
    return await update_attendance(
        db, record, check_out=datetime.utcnow()
    )


async def list_attendance(
    db: AsyncSession, user_id: int
) -> list[Attendance]:
    return await get_attendance_list(db, user_id=user_id)