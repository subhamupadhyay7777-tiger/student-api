from pydantic import BaseModel, EmailStr, ConfigDict

class StudentBase(BaseModel):
    name: str
    roll_no: int
    branch: str
    email: EmailStr

class StudentCreate(StudentBase):
    pass

class StudentUpdate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int

    model_config = ConfigDict(from_attributes=True)