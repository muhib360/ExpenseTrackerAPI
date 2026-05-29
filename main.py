from db.db import Base, engine
from fastapi import FastAPI
from contextlib import asynccontextmanager
from routes import expenses

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(engine)
    yield

app = FastAPI(lifespan=lifespan)

app.include_router(expenses.router)