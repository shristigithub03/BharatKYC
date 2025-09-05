from pydantic import BaseModel, EmailStr

# Common fields
class UserBase(BaseModel):
    name: str
    email: EmailStr   # better validation for emails
    phone: str
    document_type: str | None = None
    document_number: str | None = None

# Input model for creating users
class UserCreate(UserBase):
    pass

# Output model (response)
class UserResponse(UserBase):
    id: int

    class Config:
        from_attributes = True   # ✅ correct for Pydantic v2
