import os
from typing import AsyncGenerator
from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker

DATABASE_URL = os.getenv('DATABASE_URL', 'postgresql+asyncpg://user:password@localhost/ragbot')
is_local: bool = os.getenv('ENV') == "LOCAL"

#Engine: connection pol, created once at startup
# pool_pre_ping: verfies conns before use (handles state conns)
engine = create_async_engine(DATABASE_URL, echo=is_local, pool_pre_ping=True) #echo prints raw sql to terminal

# Session factory - blueprint for creating sessions
AsyncSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False,
    class_=AsyncSession
)

async def create_db_tables():
    """Call this on app startup to create tables if they don't exist"""
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)


# Dependency : FastAPI calls this per req, yeilds session, then closes it
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session   #fastapi injexts this into route