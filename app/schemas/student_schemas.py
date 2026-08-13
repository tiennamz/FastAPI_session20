from pydantic import BaseModel, Field, EmailStr
from enum import Enum
from typing import Optional

class StudentGender(str, Enum):
    male='male'
    female='female'
    other='other'

class CreateStudent(BaseModel):
    student_code: str = Field(min_length=3, max_length=20)
    full_name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    age: int = Field(ge=16, le=60)
    gender: StudentGender
    class_id: int
    
class UpdateStudent(BaseModel):
    student_code: Optional[str]  = Field(min_length=3, max_length=20, default=None)
    full_name: Optional[str] = Field(min_length=2, max_length=100, default=None)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(ge=16, le=60, default=None)
    gender: Optional[StudentGender] = None
    class_id: Optional[int] = None