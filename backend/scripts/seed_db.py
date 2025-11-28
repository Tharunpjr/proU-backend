import json
from pathlib import Path
from datetime import date
from sqlmodel import Session
from backend.src.db import engine
from backend.src.models import Employee, Task

ROOT = Path(__file__).resolve().parents[2]
seed_path = ROOT / "data" / "mock" / "seed_data.json"

def parse_date(d):
    if d is None:
        return None
    if isinstance(d, date):
        return d
    try:
        return date.fromisoformat(d)
    except Exception:
        return None

def seed():
    if not seed_path.exists():
        print("Seed file not found:", seed_path)
        return
    with open(seed_path, "r", encoding="utf-8-sig") as f:
        data = json.load(f)
    employees = data.get("employees", [])
    tasks = data.get("tasks", [])
    with Session(engine) as session:
        # insert employees (merge avoids duplicates)
        for e in employees:
            emp = Employee(id=e.get("id"), name=e.get("name"), role=e.get("role"), email=e.get("email"))
            session.merge(emp)
        session.commit()
        # insert tasks (convert due_date strings -> date objects)
        for t in tasks:
            due = parse_date(t.get("due_date"))
            task = Task(id=t.get("id"), title=t.get("title"), status=t.get("status"),
                        due_date=due, employee_id=t.get("employee_id"))
            session.merge(task)
        session.commit()
    print("Seeding complete. Inserted:", len(employees), "employees;", len(tasks), "tasks")

if __name__ == "__main__":
    seed()
