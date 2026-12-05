from pydantic import BaseModel, EmailStr, Field

class Student(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    age: int = Field(gt=18)
    email: EmailStr
    
student = Student(
    name ="Shweta",
    age = 20,
    email = "shweta@gmail.com",
)
print(student)
print(student.model_dump())

