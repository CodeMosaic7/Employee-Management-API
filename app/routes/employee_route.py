from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List

from app.database import get_db
from app.auth import get_current_user
from app.schemas.employee_schemas import (
    EmployeeCreate,
    EmployeeUpdate,
    EmployeeOut as EmployeeResponse,
)
from app.crud import (
    create_employee,
    get_employee_by_id,
    get_employee_by_email,
    get_employees,
    update_employee,
    delete_employee,
)

router = APIRouter(tags=["Employees"])

# CREATE-works
@router.post(
    "/employees/",
    response_model=EmployeeResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_employee_api(
    employee: EmployeeCreate,
    db: Session = Depends(get_db),
):
    if not employee.name.strip():
        raise HTTPException(status_code=400, detail="Name cannot be empty")

    if get_employee_by_email(db, employee.email):
        raise HTTPException(status_code=400, detail="Email already exists")

    return create_employee(db, employee)

# LIST (with filtering + pagination)
@router.get(
    "/employees/",
    response_model=List[EmployeeResponse],
)
def list_employees_api(
    page: int = Query(1, ge=1),
    department: str | None = None,
    role: str | None = None,
    db: Session = Depends(get_db),
):
    skip = (page - 1) * 10
    return get_employees(db, skip=skip, limit=10, department=department, role=role)

# RETRIEVE SINGLE
@router.get(
    "/employees/{employee_id}/",
    response_model=EmployeeResponse,
)
def get_employee_api(
    employee_id: int,
    db: Session = Depends(get_db),
):
    employee = get_employee_by_id(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return employee

# UPDATE
@router.put(
    "/employees/{employee_id}/",
    response_model=EmployeeResponse,
)
def update_employee_api(
    employee_id: int,
    updates: EmployeeUpdate,
    db: Session = Depends(get_db),
):
    employee = get_employee_by_id(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    return update_employee(db, employee, updates)

# DELETE
@router.delete(
    "/employees/{employee_id}/",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_employee_api(
    employee_id: int,
    db: Session = Depends(get_db),
):
    employee = get_employee_by_id(db, employee_id)
    if not employee:
        raise HTTPException(status_code=404, detail="Employee not found")

    delete_employee(db, employee)
    return
