from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    name: str
    email: EmailStr
    role: str  # admin, loan_officer, customer
    password: str

class UserUpdate(BaseModel):
    name: str | None = None
    role: str | None = None

class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str

    class Config:
        from_attributes = True