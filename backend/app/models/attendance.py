from datetime import datetime

import sqlalchemy as sa
from sqlalchemy.orm import Mapped, mapped_column

from backend.app.db.base import Base


class Attendance(Base):
    __tablename__ = "attendance"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(
        sa.ForeignKey("users.id"), index=True
    )
    check_in: Mapped[datetime] = mapped_column(default=datetime.utcnow)
    check_out: Mapped[datetime | None] = mapped_column(default=None)