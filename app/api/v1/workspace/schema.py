from .model import WorkspaceBase
import uuid
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel

class WorkspaceCreate(WorkspaceBase):
    """Cleint send this. owner_id and tenant_id injected from JWT"""
    pass

class WorkspacePublic(WorkspaceBase):
    id: uuid.UUID
    tenant_id: uuid.UUID
    owner_id: uuid.UUID
    created_at: datetime


class WorkspaceUpdate(SQLModel):
    name: Optional[str] = None
    description: Optional[str] = None
    is_public: Optional[bool] = None