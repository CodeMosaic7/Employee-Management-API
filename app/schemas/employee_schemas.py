from datetime import date
from pydantic import BaseModel, EmailStr
from typing import Optional 

"""Pydantic schemas for Employee. Used for data validation and serialization."""
class EmployeeBase(BaseModel):
    name: str
    position: str
    hire_date: date
    salary: int
    department: str
    email: str
    phone: str
    address: str

class EmployeeCreate(EmployeeBase):
    password: str

class EmployeeUpdate(EmployeeBase):
    name: Optional[str]
    position: Optional[str]
    hire_date: Optional[date]
    salary: Optional[int]
    department: Optional[str]
    email: Optional[EmailStr]
    phone: Optional[str]
    address: Optional[str]

class EmployeeInDB(EmployeeBase):
    id: int
    class Config:
        orm_mode = True

class EmployeeOut(EmployeeBase):
    id: int

    class Config:
        orm_mode = True