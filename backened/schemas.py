from pydantic import BaseModel, Field, EmailStr 

from datetime import date


# -------------------------
# DEPARTMENT
# -------------------------

class DepartmentCreate(BaseModel):
    name: str = Field(min_length=2, max_length=50)

    manager_name: str = Field(
        min_length=2,
        max_length=50
    )


class DepartmentResponse(DepartmentCreate):
    id: int

    class Config:
        from_attributes = True


# -------------------------
# EMPLOYEE
# -------------------------



class EmployeeCreate(BaseModel):
    name: str = Field(min_length=3,max_length=50)
    salary: int = Field(minimum=1000,maximum=3000000)
    designation: str = Field(min_length=2,max_length=28)
    joining_date: date
    email : EmailStr  #str = Field(min_length=6,max_length=80)
    department_id: int = Field(ge = 1, le = 1000) #ge - greater than or equal to, le - less than or equal to
    
    
class EmployeeResponse(EmployeeCreate):
    id: int 
    
    class Config:
        form_attributes = True  