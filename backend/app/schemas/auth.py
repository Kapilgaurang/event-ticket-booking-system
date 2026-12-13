
from pydantic import BaseModel, ConfigDict, EmailStr, Field


# Schema for user registration
class UserRegister(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


# Schema for user login
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# Schema for user information returned by the API
class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    is_admin: bool

    model_config = ConfigDict(from_attributes=True)


# Schema for JWT access token response
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
