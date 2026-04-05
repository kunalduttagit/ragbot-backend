from __future__ import annotations
from typing import Optional, List, TYPE_CHECKING
from sqlmodel import Field, SQLModel, Relationship
from pydantic import EmailStr
import uuid
from datetime import datetime, timezone

if TYPE_CHECKING:
    from app.api.v1.workspace.model import Workspace

# Base
class UserBase(SQLModel):
    email: EmailStr = Field(unique=True, index=True)
    full_name: str

#Database Model
class User(UserBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    hashed_password: str
    is_active: bool = Field(default=True)
    tenant_id: uuid.UUID = Field(index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    workspaces: List["Workspace"] = Relationship(back_populates="owner")