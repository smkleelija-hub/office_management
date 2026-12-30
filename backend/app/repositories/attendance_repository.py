from datetime import datetime

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from backend.app.models.attendance import Attendance


async def create_attendance(
    db: AsyncSession, user_id: int, check_in: datetime
) -> Attendance:
    record = Attendance(user_id=user_id, check_in=check_in)
    db.add(record)
    await db.commit()
    await db.refresh(record)
    return record


async def find_open_attendance(
    db: AsyncSession, user_id: int
) -> Attendance | None:
    result = await db.execute(
        select(Attendance)
        .where(Attendance.user_id == user_id)
        .where(Attendance.check_out.is_(None))
        .order_by(Attendance.check_in.desc())
    )
    return result.scalars().first()


async def update_attendance(
    db: AsyncSession, record: Attendance, check_out: datetime
) -> Attendance:
    record.check_out = check_out
    await db.commit()
    await db.refresh(record)
    return record


async def get_attendance_list(
    db: AsyncSession, user_id: int
) -> list[Attendance]:
    result = await db.execute(
        select(Attendance)
        .where(Attendance.user_id == user_id)
        .order_by(Attendance.check_in.desc())
    )
    return list(result.scalars().all())