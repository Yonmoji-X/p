from pydantic import BaseModel
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    password: str

class UserResponse(BaseModel):
    id: int
    username: str
    class Config:
        from_attributes = True

class PostCreate(BaseModel):
    content: str

class PostResponse(BaseModel):
    id: int
    content: str
    created_at: datetime
    user_id: int
    user: UserResponse
    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token: str
    token_type: str