from sqlmodel import Session, select
from backend.src.db import engine
from backend.src.models import Employee, Task

with Session(engine) as s:
    employees = s.exec(select(Employee)).all()
    tasks = s.exec(select(Task)).all()
    print("Employees:", len(employees))
    print("Tasks:", len(tasks))
