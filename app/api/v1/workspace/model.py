from __future__ import annotations
import uuid
from datetime import datetime, timezone
from typing import TYPE_CHECKING, Optional
from sqlmodel import Field, Relationship, SQLModel

if TYPE_CHECKING:
    from ..user.model import User

#Base
class WorkspaceBase(SQLModel):
    name: str = Field(index=True)
    description: Optional[str] = None
    is_public: bool = Field(default=False)

#DB Table
class Workspace(WorkspaceBase, table=True):
    id: uuid.UUID = Field(default_factory=uuid.uuid4, primary_key=True)
    tenant_id: uuid.UUID = Field(index=True)
    owner_id: uuid.UUID = Field(foreign_key="user.id", index=True)
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    owner: Optional["User"] = Relationship(back_populates="workspaces")


#id = tenant_id, but if in future, two users
# say of same org Acme were to share workspace
# old users use it as is, but now tenant id for A & B
# are abs same, so share it easily, no change in code req
# Open/Closed (open for extension : orgs, closed for mod : existing don't change)

