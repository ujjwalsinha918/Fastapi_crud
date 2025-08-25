from pydantic import BaseModel

# Shared base
class UserBase(BaseModel):
    username: str
    email: str | None = None

# For creating a new user (input)
class UserCreate(UserBase):
    pass

# For returning user data (output)
class UserResponse(UserBase):
    id: int

    class Config:
        orm_mode = True   # ✅ Important: allows returning SQLAlchemy objects
