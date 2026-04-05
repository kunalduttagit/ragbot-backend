from fastapi import APIRouter
from .injest.controller import router as injest_router
from .chat.controller import router as chat_router

api_router = APIRouter(prefix='/v1')
api_router.include_router(injest_router, prefix='/injest')
api_router.include_router(chat_router, prefix='/chat')