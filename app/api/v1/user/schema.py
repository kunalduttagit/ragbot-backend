from .model import UserBase
from sqlmodel import SQLModel
from typing import Optional, List, TYPE_CHECKING
from pydantic import EmailStr
import uuid
from datetime import datetime

if TYPE_CHECKING:
    from ..workspace.schema import WorkspacePublic

class UserCreate(UserBase):
    """Received from client on registration"""
    password: str


class UserPublic(UserBase):
    """Send to client"""
    id: uuid.UUID
    tenant_id: uuid.UUID
    is_active: bool
    created_at: datetime
    full_name: str


class UserUpdate(SQLModel):
    """PATCH semantics"""
    full_name: Optional[str] = None
    email: Optional[EmailStr] = None
    password: Optional[str] = None


class UserWithWorkspaces(UserPublic):
    """Extended response when we need user + workspace"""
    workspaces: List["WorkspacePublic"] = []