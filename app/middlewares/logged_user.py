from app.features.auth.schemas import UserModel


def logged_user_id() -> int:
    logged_user = UserModel(id=1, username='', password='', email='')
    return logged_user.id if logged_user.id is not None else 0
