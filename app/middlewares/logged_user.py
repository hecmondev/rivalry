from app.features.auth.schemas import UserModel


def logged_user_id() -> int:
    logged_user = UserModel(
        id=1,
        first_name='Guido',
        last_name='Rossum',
        username='guido',
        password='123',
        email='guido@python.com',
    )
    return logged_user.id if logged_user.id is not None else 0
