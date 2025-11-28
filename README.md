🧩 ProU Technology – Track 2 Backend (API + Database)

A fully functional RESTful Task Management API built for the ProU Technology Internship Coding Challenge (Track 2).
This backend exposes endpoints to manage Employees and Tasks, including CRUD operations and filtering, backed by a SQLite database.

🚀 Tech Stack
Backend Framework

FastAPI (Python)

ORM / Models

SQLModel (built on SQLAlchemy + Pydantic)

Database

SQLite (file-based)

Server

Uvicorn (local development)

Gunicorn + UvicornWorker (Render deployment)

📁 Project Structure
proU-backend/
│── backend/
│   ├── src/
│   │   ├── main.py                # FastAPI app entry point
│   │   ├── db.py                  # DB engine + create_tables()
│   │   ├── models/
│   │   │   └── __init__.py        # Employee, Task models
│   │   ├── routers/
│   │   │   ├── employees.py       # Employee CRUD routes
│   │   │   ├── tasks.py           # Task CRUD + filtering
│── data/
│   └── mock/seed_data.json        # Seed data (employees + tasks)
│── backend/scripts/
│   ├── init_db_runner.py          # Initialize DB tables
│   ├── seed_db.py                 # Insert mock seed data
│   ├── verify_counts.py           # Validate inserted rows
│── requirements.txt
└── README.md

🧪 Features Implemented (Meets All Track-2 Requirements)
✔ RESTful API Design

Endpoints follow proper REST standards with clear request/response models.

✔ CRUD Operations for Employees & Tasks

Create employee

List employees

Create task

Update task

Delete task

Filter tasks by status

Retrieve tasks with employee detail

✔ Database Schema with Relationship

One-to-many: One Employee → Many Tasks

employee_id foreign key in Task

✔ Validation + Error Handling

Input validation via Pydantic/SQLModel

Proper HTTP status codes

Graceful handling of missing records

✔ Clean Modular Code

Models → /models

Routers → /routers

DB handling → /db.py

No mixed logic

✔ Bonus (Optional)

Endpoints structured to support authentication later

Ready for fullstack integration

📌 API Endpoints
🔹 Employees
Method	Endpoint	Description
GET	/employees	Get all employees
POST	/employees	Create an employee

Example request:

{
  "name": "Alice Johnson",
  "role": "Frontend Developer",
  "email": "alice@example.com"
}

🔹 Tasks
Method	Endpoint	Description
GET	/tasks	List all tasks
GET	/tasks?status=Pending	Filter by status
GET	/tasks/with_employee	Get tasks + employee data
POST	/tasks	Create a task
PUT	/tasks/{id}	Update task
DELETE	/tasks/{id}	Delete

Example create request:

{
  "title": "Build login page",
  "status": "In Progress",
  "employee_id": 1,
  "due_date": "2025-11-15"
}

🛠 Setup & Run (Local)
1. Clone repo
git clone https://github.com/Tharunpjr/proU-backend.git
cd proU-backend

2. Create & activate virtual environment
python -m venv .venv
.venv\Scripts\activate   # (Windows)

3. Install dependencies
pip install -r requirements.txt

4. Initialize database (tables only)
python -m backend.scripts.init_db_runner

5. Seed mock data
python -m backend.scripts.seed_db

6. Run server locally
uvicorn backend.src.main:app --reload


Server runs at:
👉 http://127.0.0.1:8000

Documentation:
👉 http://127.0.0.1:8000/docs
 (Swagger UI)
👉 http://127.0.0.1:8000/redoc

☁ Deployment (Render)
Build Command
pip install -r requirements.txt

Start Command
gunicorn backend.src.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:$PORT

Environment Variables
Key	Value
DATABASE_PATH	/opt/render/project/src/backend/data/database.db
Persistent Disk

Mount to:

/opt/render/project/src/backend/data


Upload seed manually (or run seed script once via shell).
