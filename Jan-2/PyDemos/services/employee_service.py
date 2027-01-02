from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Employee
from repositories import employee_repository


def get_all(db: Session):
    return employee_repository.get_all_employees(db)


def get_by_id(db: Session, emp_id: int):

    employee = employee_repository.get_employee_by_id(
        db, emp_id
    )

    if employee is None:
        raise HTTPException(
            status_code=404,
            detail="Employee not found"
        )

    return employee


def create(db: Session, employee_data):

    employee = Employee(
        emp_name=employee_data.emp_name,
        email=employee_data.email,
        salary=employee_data.salary,
        dept_id=employee_data.dept_id
    )

    return employee_repository.save_employee(
        db, employee
    )


def delete(db: Session, emp_id: int):

    employee = get_by_id(db, emp_id)

    employee_repository.delete_employee(
        db, employee
    )

    return {"message": "Employee deleted successfully"}