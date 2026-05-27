from fastapi import FastAPI

from .database import Base
from .database import engine

from .routes import auth_routes

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(
    auth_routes.router,
    prefix="/auth",
    tags=["Auth"]
)

@app.get("/")
def home():

    return {
        "message": "Auth API running"
    }