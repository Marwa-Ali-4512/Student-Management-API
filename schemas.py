
from pydantic import BaseModel, Field, EmailStr

class Student(BaseModel):
    name: str
    age: int = Field(gt=0, le=120)
    course: str
    email: EmailStr