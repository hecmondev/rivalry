from .config import load_settings
from app.core.mixins import BinnacleMixin
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = load_settings().database_url

engine = create_async_engine(DATABASE_URL)

Session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class Base(DeclarativeBase, BinnacleMixin):
    pass
