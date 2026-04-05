import uuid

from fastapi import APIRouter, Depends

from app.api.v1.user.service import UserService
from app.db.session import get_session
from sqlalchemy.ext.asyncio import AsyncSession
from .schema import UserCreate, UserPublic

router = APIRouter()

# DI factory - called by FastAPI per request
def get_user_service(session: AsyncSession = Depends(get_session)) -> UserService:
    return UserService(session)

@router.post("/", response_model=UserPublic, status_code=201)
async def register_user(
    data: UserCreate,
    service: UserService = Depends(get_user_service),
):
    return await service.register(data)

@router.get("/{user_id}", response_model=UserPublic)
async def get_user(
    user_id: uuid.UUID,
    service: UserService = Depends(get_user_service)
):
    return await service.get_user(user_id)