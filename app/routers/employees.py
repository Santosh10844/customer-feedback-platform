
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.dependencies import require_role
from app.core.security import hash_password
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate, EmployeeResponse


router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


# Create employee
@router.post("/", response_model=EmployeeResponse, status_code=status.HTTP_201_CREATED)
def create_employee(
    employee_data: EmployeeCreate,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    existing_employee = db.scalar(
        select(Employee).where(Employee.email == employee_data.email)
    )

    if existing_employee:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    new_employee = Employee(
        employee_name=employee_data.employee_name,
        email=employee_data.email,
        hashed_password=hash_password(employee_data.password),
        role=employee_data.role,
        company_id=current_employee.company_id
    )

    db.add(new_employee)
    db.commit()
    db.refresh(new_employee)

    return new_employee


# Get all employees
@router.get("/", response_model=list[EmployeeResponse])
def get_employees(
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    employees = db.scalars(select(Employee)).all()

    return employees


# Get employee by ID
@router.get("/{employee_id}", response_model=EmployeeResponse)
def get_employee_by_id(
    employee_id: int,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return employee


# Update employee
@router.put("/{employee_id}", response_model=EmployeeResponse)
def update_employee(
    employee_id: int,
    employee_data: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    existing_employee = db.scalar(
        select(Employee).where(
            Employee.email == employee_data.email,
            Employee.id != employee_id
        )
    )

    if existing_employee:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    employee.employee_name = employee_data.employee_name
    employee.email = employee_data.email
    employee.role = employee_data.role

    db.commit()
    db.refresh(employee)

    return employee


# Deactivate employee
@router.patch("/{employee_id}/deactivate", response_model=EmployeeResponse)
def deactivate_employee(
    employee_id: int,
    db: Session = Depends(get_db),
    current_employee: Employee = Depends(require_role("Admin"))
):
    employee = db.get(Employee, employee_id)

    if employee is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    employee.is_active = False

    db.commit()
    db.refresh(employee)

    return employee
