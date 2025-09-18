from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, example="João Silva")
    email: EmailStr = Field(..., example="joao@email.com")
    age: Optional[int] = Field(None, ge=0, le=150, example=30)
    
    class Config:
        schema_extra = {
            "example": {
                "name": "João Silva",
                "email": "joao@email.com",
                "age": 30
            }
        }

#atualização de usuário (o de cima é a criação)
class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=100, example="João Santos")
    email: Optional[EmailStr] = Field(None, example="joao.santos@email.com")
    age: Optional[int] = Field(None, ge=0, le=150, example=31)


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    age: Optional[int]
    created_at: datetime
    updated_at: Optional[datetime]
    
    class Config:
        orm_mode = True  