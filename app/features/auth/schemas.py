from pydantic import BaseModel, ConfigDict
from typing import Optional


class UserModel(BaseModel):
    id: Optional[int] = None
    username: str
    password: str
    email: str
    active: Optional[bool] = True

    model_config = ConfigDict(
        extra='ignore',
        from_attributes=True,
        json_schema_extra={
            'example': {
                'username': 'hector',
                'password': '123',
                'email': 'hector@dev_locally.com',
                'active': 'true',
            }
        },
    )
