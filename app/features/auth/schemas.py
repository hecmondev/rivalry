from app.core.database import Session
from app.features.auth.models import User
from pydantic import BaseModel, ConfigDict, EmailStr
from pydantic_async_validation import AsyncValidationModelMixin, async_field_validator
from sqlalchemy import select
from typing import Optional


class UserModel(AsyncValidationModelMixin, BaseModel):
    id: Optional[int] = None
    first_name: str
    middle_name: Optional[str] = None
    last_name: str
    second_last_name: Optional[str] = None
    username: str
    password: str
    email: EmailStr
    active: Optional[bool] = True

    model_config = ConfigDict(
        extra='ignore',
        from_attributes=True,
        json_schema_extra={
            'example': {
                'first_name': 'Hector',
                'last_name': 'Montoya',
                'username': 'hector',
                'password': '123',
                'email': 'hector@dev.com',
                'active': 'true',
            }
        },
    )

    @async_field_validator('username')
    async def validate_username_async(self, value: str) -> str:
        breakpoint()
        session = Session()
        query = await session.execute(select(User).where(User.username == value))
        found_username = query.scalars().first()
        if found_username:
            raise ValueError('This username already exists')
        return value
