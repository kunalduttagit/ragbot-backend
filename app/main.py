from fastapi import FastAPI

from app.db.session import create_db_tables
from .api.v1.router import api_router
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_tables() #runs on startup
    yield #app runs here
    #shutdown cleanup

app = FastAPI(title="RAG backend", lifespan=lifespan)

@app.get('/')
def health_check():
    return {"message" : "If you are seeing this, your app is working completely awesome"}

app.include_router(api_router)
