from .router import load_routers
from app.core.config import Settings, load_settings
from app.core.database import engine
from app.core.project import load_project_metadata
from app.features.auth.services import UserService
from fastapi import Depends, FastAPI, Request
from fastapi.concurrency import asynccontextmanager
from fastapi.templating import Jinja2Templates
from typing import Annotated


@asynccontextmanager
async def lifespan(_: FastAPI):
    # startup entry point before it was @app.on_event('startup') decorator
    yield
    # Shutdown
    await engine.dispose()


app = FastAPI(lifespan=lifespan)
name, description, version = load_project_metadata()
app.title = name.capitalize()
app.description = description
app.version = version

load_routers(app)

templates = Jinja2Templates(directory='templates')


@app.get('/settings')
async def get_settings(settings: Annotated[Settings, Depends(load_settings)]):
    return {'db_url': settings.database_url}


@app.get('/template')
async def render(request: Request):
    user_service = UserService()
    users = await user_service.find_all()
    print('GOTTEN USERS ---->', users)
    print('GOTTEN USERS COUNT ---->', len(users))
    return templates.TemplateResponse(request, 'user/list.html', {'users': users})


app.frontend(path='/', directory='web')
