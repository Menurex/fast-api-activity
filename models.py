from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, Field, EmailStr


class UserCreate(BaseModel):

    name: str = Field(..., min_length=3, max_length=100)
    email: EmailStr
    age: int = Field(..., le=120, ge=18)
    role: str

class UserUpdate(BaseModel):

    name: Optional[str] = Field(default=None, min_length=3, max_length=100)
    email: Optional[EmailStr] = Field(default=None)
    age: Optional[int] = Field(default=None, le=120, ge=18)
    role: Optional[str] = Field(default=None)

class UserResponse(BaseModel):

    id: int
    name: str
    email: str
    age: int
    role: str
    created_at: datetime
    updated_at: Optional[datetime] = None

class UserListResponse(BaseModel):

    users: List[UserResponse]
    total: int
    limit: int
    offset: int
