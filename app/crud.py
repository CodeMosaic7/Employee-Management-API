from sqlalchemy.orm import Session
from passlib.context import CryptContext

from app.models.employee_model import Employee
from app.schemas.employee_schemas import EmployeeCreate, EmployeeUpdate


pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto",
    bcrypt__rounds=12,
    bcrypt__truncate_error=True  
)

def hash_password(password: str) -> str:
    if len(password.encode('utf-8')) > 72:
        password = password[:72]
    return pwd_context.hash(password)

def verify_password(plain: str, hashed: str) -> bool:
    return pwd_context.verify(plain, hashed)

def get_employee_by_id(db: Session, employee_id: int):
    return db.query(Employee).filter(Employee.id == employee_id).first()

def get_employee_by_email(db: Session, email: str):
    return db.query(Employee).filter(Employee.email == email).first()

def create_employee(db: Session, employee: EmployeeCreate):
    db_employee = Employee(
        name=employee.name.strip(),
        email=employee.email,
        department=employee.department,
        position=employee.position,
        hashed_password=hash_password(employee.password),
        salary=employee.salary,
        address=employee.address,
        hire_date=employee.hire_date,
        phone=employee.phone
    )
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee


def get_employees(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    department: str | None = None,
    role: str | None = None,
):
    query = db.query(Employee)
    if department:
        query = query.filter(Employee.department == department)
    if role:
        query = query.filter(Employee.role == role)
    return query.offset(skip).limit(limit).all()

def update_employee(db: Session, db_employee: Employee, updates: EmployeeUpdate):
    if updates.name is not None:
        db_employee.name = updates.name.strip()
    if updates.department is not None:
        db_employee.department = updates.department
    if updates.position is not None:
        db_employee.position = updates.position 
    if updates.salary is not None:
        db_employee.salary = updates.salary
    if updates.address is not None:
        db_employee.address = updates.address
    if updates.phone is not None:
        db_employee.phone = updates.phone   
    
    

    db.commit()
    db.refresh(db_employee)
    return db_employee

def delete_employee(db: Session, db_employee: Employee):
    db.delete(db_employee)
    db.commit()
