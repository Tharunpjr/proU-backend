from fastapi import APIRouter, HTTPException, Query
from typing import List, Optional
from sqlmodel import Session, select
from backend.src.db import engine
from backend.src.models import Task, Employee

router = APIRouter()

@router.get("/", response_model=List[Task])
def list_tasks(status: Optional[str] = Query(None), employee_id: Optional[int] = Query(None)):
    with Session(engine) as session:
        q = select(Task)
        if status:
            q = q.where(Task.status == status)
        if employee_id:
            q = q.where(Task.employee_id == employee_id)
        return session.exec(q).all()

@router.get("/with_employee", response_model=List[dict])
def list_tasks_with_employee(status: Optional[str] = Query(None), employee_id: Optional[int] = Query(None)):
    with Session(engine) as session:
        q = select(Task)
        if status:
            q = q.where(Task.status == status)
        if employee_id:
            q = q.where(Task.employee_id == employee_id)
        tasks = session.exec(q).all()

        emp_ids = {t.employee_id for t in tasks if t.employee_id is not None}
        employees = {}
        if emp_ids:
            q2 = select(Employee).where(Employee.id.in_(emp_ids))
            for e in session.exec(q2).all():
                employees[e.id] = {"id": e.id, "name": e.name, "role": e.role, "email": e.email}

        result = []
        for t in tasks:
            d = t.dict()
            d["employee"] = employees.get(t.employee_id)
            result.append(d)
        return result

@router.post("/", response_model=Task, status_code=201)
def create_task(task: Task):
    with Session(engine) as session:
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@router.put("/{task_id}", response_model=Task)
def update_task(task_id: int, updated: Task):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        task.title = updated.title
        task.status = updated.status
        task.due_date = updated.due_date
        task.employee_id = updated.employee_id
        session.add(task)
        session.commit()
        session.refresh(task)
        return task

@router.delete("/{task_id}", status_code=204)
def delete_task(task_id: int):
    with Session(engine) as session:
        task = session.get(Task, task_id)
        if not task:
            raise HTTPException(status_code=404, detail="Task not found")
        session.delete(task)
        session.commit()
        return None
