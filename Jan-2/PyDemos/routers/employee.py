from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database import get_db
from schemas import EmployeeCreate, EmployeeResponse
from services import employee_service

router = APIRouter(
    prefix="/employees",
    tags=["Employees"]
)


@router.get("/", response_model=list[EmployeeResponse])
def get_employees(db: Session = Depends(get_db)):
    return employee_service.get_all(db)


@router.get("/{emp_id}", response_model=EmployeeResponse)
def get_employee(
    emp_id: int,
    db: Session = Depends(get_db)
):
    return employee_service.get_by_id(db, emp_id)


@router.post("/", response_model=EmployeeResponse, status_code=201)
def add_employee(
    employee: EmployeeCreate,
    db: Session = Depends(get_db)
):
    return employee_service.create(db, employee)


@router.delete("/{emp_id}")
def delete_employee(
    emp_id: int,
    db: Session = Depends(get_db)
):
    return employee_service.delete(db, emp_id)