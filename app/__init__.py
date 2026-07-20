from .core.config import INSTALLED_APPS, MODEL_FILE_NAME
from importlib import import_module

for app in INSTALLED_APPS:
    try:
        import_module(f'{app}.{MODEL_FILE_NAME[:-3]}')
    except ModuleNotFoundError as e:
        print(f'Error on importing the models for migrations: {e.msg}')
        continue
