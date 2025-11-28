from fastapi import FastAPI
from backend.src.db import init_db
from backend.src.routers.employees import router as employees_router
from backend.src.routers.tasks import router as tasks_router

app = FastAPI(title="ProU Task API")

@app.on_event("startup")
def on_startup():
    init_db()

app.include_router(employees_router, prefix="/employees", tags=["employees"])
app.include_router(tasks_router, prefix="/tasks", tags=["tasks"])

@app.get("/")
def root():
    return {"status": "ok"}
