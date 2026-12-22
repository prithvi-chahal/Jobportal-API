from pydantic import BaseModel, EmailStr, ConfigDict, Field
from typing import Literal



class UserCreate(BaseModel):

    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=4)
    role: Literal["candidate", "employer"] = "candidate"



class UserResponse(BaseModel):

    id: int
    name: str
    email: EmailStr
    role: str

    model_config = ConfigDict(from_attributes=True)


class token(BaseModel):

    access_token : str
    token_type : str    