from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# keys for alembic automatic generation setting
APP_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = 'app'
MODEL_FILE_NAME = 'models.py'
INSTALLED_APPS = ['app.features.auth']


# global env settings
class Settings(BaseSettings):
    def __init__(self) -> None:
        super().__init__()

    database_url: str
    # apy_secret_key: SecretStr

    # set up path
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8')


@lru_cache
def load_settings() -> Settings:
    return Settings()
