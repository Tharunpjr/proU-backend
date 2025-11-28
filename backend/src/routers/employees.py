from fastapi import APIRouter, HTTPException
from typing import List
from sqlmodel import Session, select
from backend.src.db import engine
from backend.src.models import Employee

router = APIRouter()

@router.get("/", response_model=List[Employee])
def list_employees():
    with Session(engine) as session:
        employees = session.exec(select(Employee)).all()
        return employees

@router.post("/", response_model=Employee, status_code=201)
def create_employee(emp: Employee):
    with Session(engine) as session:
        session.add(emp)
        session.commit()
        session.refresh(emp)
        return emp
