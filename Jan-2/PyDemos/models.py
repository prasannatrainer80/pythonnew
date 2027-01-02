
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Department(Base):

    __tablename__ = "department"

    dept_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    dept_name = Column(
        String(100),
        nullable=False
    )

    employees = relationship(
        "Employee",
        back_populates="department"
    )


class Employee(Base):

    __tablename__ = "employee"

    emp_id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    emp_name = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(100),
        unique=True
    )

    salary = Column(Float)

    dept_id = Column(
        Integer,
        ForeignKey("department.dept_id")
    )

    department = relationship(
        "Department",
        back_populates="employees"
    )
