from pydantic import BaseModel, EmailStr


class EmployeeCreate(BaseModel):

    emp_name: str
    email: EmailStr
    salary: float
    dept_id: int


class EmployeeResponse(BaseModel):

    emp_id: int
    emp_name: str
    email: EmailStr
    salary: float
    dept_id: int

    class Config:
        from_attributes = True