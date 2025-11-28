from typing import Optional
from datetime import date
from sqlmodel import SQLModel, Field

class Employee(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    role: Optional[str] = None
    email: Optional[str] = None

class Task(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    title: str
    status: str = Field(default="Pending")
    due_date: Optional[date] = None
    employee_id: Optional[int] = Field(default=None, foreign_key="employee.id")
