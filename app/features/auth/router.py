from .schemas import UserModel
from .services import UserService
from fastapi import APIRouter, status

router = APIRouter(tags=['users'])


@router.post('/users', response_model=UserModel, status_code=status.HTTP_201_CREATED)
async def create_user(user_model: UserModel):
    user_service = UserService()
    new_user = await user_service.add_user(user_model)
    return new_user
    # return JSONResponse(
    #     status_code=status.HTTP_201_CREATED, content=jsonable_encoder(new_user)
    # )
