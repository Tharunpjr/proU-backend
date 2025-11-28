from sqlmodel import SQLModel, create_engine
from pathlib import Path
from backend.src.models import Employee, Task

DB_PATH = Path(__file__).resolve().parents[1] / "data" / "database.db"
DB_PATH.parent.mkdir(parents=True, exist_ok=True)
DATABASE_URL = f"sqlite:///{DB_PATH.as_posix()}"

engine = create_engine(DATABASE_URL, echo=False)

def init_db():
    """Create database file and tables if they don't exist."""
    SQLModel.metadata.create_all(engine)
