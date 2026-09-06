from enum import Enum
from app.models.role_model import RoleBase
from uuid import UUID
from pydantic import BaseModel


class IRoleCreate(RoleBase):
    pass


# Manually make fields optional (remove @optional)
class IRoleUpdate(BaseModel):  # Change to inherit from BaseModel or keep RoleBase if needed
    # Assuming RoleBase has fields like 'name'; redefine as optional
    name: str | None = None
    # Add other fields from RoleBase as optional, e.g.:
    # description: str | None = None


class IRoleRead(RoleBase):
    id: UUID


class IRoleEnum(str, Enum):
    admin = "admin"
    manager = "manager"
    user = "user"
