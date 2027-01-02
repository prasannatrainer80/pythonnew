from sqlalchemy import Column, Integer, String, Float, ForeignKey
from database import Base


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