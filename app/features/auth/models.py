from app.core.database import Base
from app.core.mixins import BinnacleMixin
from sqlalchemy import (
    Boolean,
    ForeignKey,
    Integer,
    String,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship


class User(Base, BinnacleMixin):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    first_name: Mapped[str] = mapped_column(String(25))
    middle_name: Mapped[str] = mapped_column(String(25), nullable=True)
    last_name: Mapped[str] = mapped_column(String(25))
    second_last_name: Mapped[str] = mapped_column(String(25), nullable=True)
    username: Mapped[str] = mapped_column(String(50), unique=True)
    password: Mapped[str] = mapped_column(String(200))
    email: Mapped[str] = mapped_column(String(120), unique=True)
    active: Mapped[bool] = mapped_column(Boolean, server_default=text('true'))

    roles: Mapped[list['Profile']] = relationship()


class Role(Base, BinnacleMixin):
    __tablename__ = 'role'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(25))
    description: Mapped[str] = mapped_column(String(200), nullable=True)
    owner: Mapped[bool] = mapped_column(Boolean, server_default=text('false'))


class Profile(Base, BinnacleMixin):
    __tablename__ = 'profile'

    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'), primary_key=True)
    role_id: Mapped[int] = mapped_column(ForeignKey('role.id'), primary_key=True)

    role: Mapped['Role'] = relationship()
