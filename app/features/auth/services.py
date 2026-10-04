from .models import User
from .schemas import UserModel
from app.core.database import Session
from app.middlewares.logged_user import logged_user_id
from sqlalchemy import select


class UserService:
    async def find_all(self) -> list[UserModel]:
        session = Session()
        users = await session.execute(select(User).where(User.active))
        return [UserModel.model_validate(user) for user in users.scalars().all()]

    async def add_user(self, user_model: UserModel) -> UserModel:
        breakpoint()
        new_user = User(**user_model.model_dump())
        new_user.created_by = logged_user_id()

        session = Session()
        print('NEW USER TO BE CREATED -->', new_user)
        session.add(new_user)
        await session.commit()
        # refresh the user in memory before return it
        await session.refresh(new_user)

        user_model = UserModel.model_validate(new_user)
        return user_model
