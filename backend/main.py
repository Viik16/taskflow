import time
from fastapi import FastAPI, Depends, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List, Optional

from backend.database import engine, get_db, init_db
from backend.models import User, Project, Task
from backend.schemas import UserCreate, UserResponse, ProjectCreate, ProjectResponse, TaskCreate, TaskResponse, QuickAddTaskRequest
from backend.algorithms import insertion_sort, binary_search, linear_search
from backend.ai_parser import parse_quick_add

app = FastAPI()

# Middleware: हर रिक्वेस्ट का टाइम नापने के लिए
@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    process_time = (time.time() - start_time) * 1000
    print(f"{request.method} {request.url.path} - {process_time:.2f}ms")
    return response

# CORS सेटअप (ताकि Frontend बैकएंड से बात कर सके)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500", "http://localhost:5500"],
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

@app.on_event("startup")
def on_startup():
    init_db()

@app.post("/users", response_model=UserResponse, status_code=201)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    db_user = User(email=user.email)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@app.get("/users", response_model=List[UserResponse])
def list_users(db: Session = Depends(get_db)):
    return db.query(User).all()

@app.post("/projects", response_model=ProjectResponse, status_code=201)
def create_project(project: ProjectCreate, db: Session = Depends(get_db)):
    db_project = Project(title=project.title, owner_id=project.owner_id)
    db.add(db_project)
    db.commit()
    db.refresh(db_project)
    return db_project

@app.get("/projects", response_model=List[ProjectResponse])
def list_projects(db: Session = Depends(get_db)):
    return db.query(Project).all()

@app.get("/projects/stats")
def get_project_stats(db: Session = Depends(get_db)):
    stats = db.query(
        Project.id, Project.title, func.count(Task.id).label("total_tasks")
    ).outerjoin(Task, Project.id == Task.project_id).group_by(Project.id).all()
    return [{"project_id": s.id, "title": s.title, "total_tasks": s.total_tasks} for s in stats]

@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    db_task = Task(**task.model_dump())
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task

@app.get("/tasks", response_model=List[TaskResponse])
def list_tasks(sort: Optional[str] = None, db: Session = Depends(get_db)):
    tasks = db.query(Task).all()
    tasks_dicts = [{"id": t.id, "title": t.title, "priority": t.priority, "due_date": t.due_date, "project_id": t.project_id} for t in tasks]
    
    if sort == "priority":
        priority_map = {"low": 1, "medium": 2, "high": 3}
        for t in tasks_dicts: t["_rank"] = priority_map.get(t["priority"], 2)
        insertion_sort(tasks_dicts, "_rank")
        for t in tasks_dicts: del t["_rank"]
            
    return tasks_dicts

@app.get("/tasks/search", response_model=TaskResponse)
def search_tasks(title: str, algo: str = "binary", db: Session = Depends(get_db)):
    tasks = db.query(Task).all()
    index_records = [{"id": t.id, "title": t.title} for t in tasks]
    
    if algo == "binary":
        insertion_sort(index_records, "title")
        idx = binary_search(index_records, title, "title")
    else:
        idx = linear_search(index_records, title, "title")
        
    if idx == -1: raise HTTPException(status_code=404, detail="Task not found")
    return db.query(Task).filter(Task.id == index_records[idx]["id"]).first()

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskCreate, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404, detail="Task not found")
    for key, value in task_update.model_dump().items(): setattr(task, key, value)
    db.commit()
    db.refresh(task)
    return task

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    task = db.query(Task).filter(Task.id == task_id).first()
    if not task: raise HTTPException(status_code=404, detail="Task not found")
    db.delete(task)
    db.commit()
    return {"message": "Task deleted"}

@app.post("/tasks/quick-add", response_model=TaskResponse, status_code=201)
def quick_add_task(request: QuickAddTaskRequest, db: Session = Depends(get_db)):
    project = db.query(Project).filter(Project.id == request.project_id).first()
    if not project: raise HTTPException(status_code=422, detail="Project not found")
    parsed_data = parse_quick_add(request.description)
    new_task = Task(title=parsed_data["title"], priority=parsed_data["priority"], due_date=parsed_data["due_date_hint"], project_id=request.project_id)
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task