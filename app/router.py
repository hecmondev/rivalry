from .features.auth.router import router as auth_router
from fastapi import FastAPI


def load_routers(app: FastAPI):
    app.include_router(auth_router)
