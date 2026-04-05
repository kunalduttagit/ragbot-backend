import uuid

from fastapi import HTTPException, status

from app.api.v1.user.model import User
from app.api.v1.user.repository import UserRepository
from app.core.security import get_password_hash
from sqlalchemy.ext.asyncio import AsyncSession

from .schema import UserCreate, UserPublic

class UserService:
    def __init__(self, session: AsyncSession):
        self.repo = UserRepository(session)

    async def register(self, data: UserCreate) -> UserPublic:
        #1. Gaurd: duplicate email
        existing = await self.repo.get_by_email(data.email)
        if existing:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )

        #2. Build DB model from DTO
        user_id = uuid.uuid4()
        user = User(
            id=user_id,
            tenant_id=user_id,
            email=data.email,
            full_name=data.full_name,
            hashed_password=get_password_hash(data.password)
        )

        #3. Persist
        saved = await self.repo.create(user)

        #. Return public DTO
        return UserPublic.model_validate(saved)
    
    async def get_user(self, user_id: uuid.UUID) -> UserPublic:
        user = await self.repo.get_by_id(user_id)
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
        
        return UserPublic.model_validate(user)
    