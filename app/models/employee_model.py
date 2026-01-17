from datetime import date
from sqlalchemy import Column, Integer, String, Date
from app.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    position = Column(String)
    hire_date = Column(Date, default=date.today)
    salary = Column(Integer)
    department = Column(String)
    email = Column(String, unique=True, index=True)
    phone = Column(String, unique=True, index=True)
    address = Column(String)
    hashed_password = Column(String, nullable=False)
