from pydantic import BaseModel, EmailStr
from datetime import datetime



class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class PostCreate(PostBase):
    pass

class Post(PostBase):
    id: int
    # title: str
    # content: str
    # published: bool = True
    created_at: datetime

    # class Config:
    #     orm_mode = True

    model_config = {
    "from_attributes": True,
    "arbitrary_types_allowed": True
    }

class UserCreate(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    email: EmailStr
    created_at: datetime

    model_config = {
    "from_attributes": True,
    "arbitrary_types_allowed": True
    }
