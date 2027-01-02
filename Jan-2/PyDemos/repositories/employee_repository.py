from sqlalchemy.orm import Session
from models import Employee


def get_all_employees(db: Session):
    return db.query(Employee).all()


def get_employee_by_id(db: Session, emp_id: int):
    return db.query(Employee).filter(
        Employee.emp_id == emp_id
    ).first()


def save_employee(db: Session, employee):
    db.add(employee)
    db.commit()
    db.refresh(employee)
    return employee


def delete_employee(db: Session, employee):
    db.delete(employee)
    db.commit()