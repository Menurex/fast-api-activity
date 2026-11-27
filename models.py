from datetime import datetime
from typing import List

from pydantic import BaseModel, Field, EmailStr


class UserCreate(BaseModel):

    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    age: int = Field(..., le=120, ge=18)
    role: str

class UserUpdate(BaseModel):

    name: str | None = Field(None, min_length=3, max_length=100)
    email: EmailStr | None = None
    age: int | None = Field(None, le=120, ge=18)
    role: str | None = None

class UserResponse(BaseModel):

    id: int
    name: str
    email: str
    age: int
    role: str
    created_at: datetime
    updated_at: datetime | None = None

class UserListResponse(BaseModel):

    users: List[UserResponse]
    total: int
    limit: int
    offset: int
