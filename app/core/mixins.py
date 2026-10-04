from dataclasses import dataclass
from datetime import datetime
from sqlalchemy import DateTime, Integer, func
from sqlalchemy.orm import Mapped, mapped_column


@dataclass
class BinnacleMixin:
    created_by: Mapped[int] = mapped_column(Integer)
    updated_by: Mapped[int] = mapped_column(Integer, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, server_default=func.now())
    updated_at: Mapped[datetime] = mapped_column(DateTime, nullable=True)
    row_version: Mapped[int] = mapped_column(Integer)

    # the row version is handled by sqlalchemy automatically
    __mapper_args__ = {'version_id_col': row_version}
