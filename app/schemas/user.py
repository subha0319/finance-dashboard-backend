from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class UserRole(str, Enum):
    viewer = "Viewer"
    analyst = "Analyst"
    admin = "Admin"


class UserStatus(str, Enum):
    active = "ACTIVE"
    inactive = "INACTIVE"


class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=50)
    email: EmailStr
    role: UserRole = UserRole.viewer
    status: UserStatus = UserStatus.active


class UserCreate(UserBase):
    pass


class UserUpdate(BaseModel):
    username: str | None = Field(default=None, min_length=3, max_length=50)
    email: EmailStr | None = None
    role: UserRole | None = None
    status: UserStatus | None = None


class UserResponse(UserBase):
    id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Backward-compatible alias
UserRead = UserResponse
