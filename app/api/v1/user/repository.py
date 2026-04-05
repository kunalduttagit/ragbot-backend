from typing import Optional
import uuid
from sqlalchemy.ext.asyncio import AsyncSession
from sqlmodel import select

from app.api.v1.user.model import User

class UserRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def get_by_email(self, email: str) -> Optional[User]:
        statement = select(User).where(User.email == email)
        result = await self.session.execute(statement)
        return result.scalar()
    
    async def get_by_id(self, user_id: uuid.UUID) -> Optional[User]:
        statement = select(User).where(User.id == user_id)
        result = await self.session.execute(statement)
        return result.scalar()
    
    async def create(self, user: User) -> User:
        self.session.add(user) #stage insert
        await self.session.commit() #fire INSERT
        await self.session.refresh(user) #re-fetch from DB (gets defaults like created_at), same object modified
        return user