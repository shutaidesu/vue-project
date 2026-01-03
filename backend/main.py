from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
import json
import os
from pathlib import Path

app = FastAPI(title="Task Management API", version="1.0.0")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Database file
DB_FILE = "tasks.json"

# Pydantic models
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: str = "medium"
    category: str = "personal"
    important: bool = False

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[str] = None
    category: Optional[str] = None
    important: Optional[bool] = None
    completed: Optional[bool] = None

class Task(TaskCreate):
    id: int
    completed: bool = False
    createdAt: str
    updatedAt: str

# Helper functions
def load_tasks() -> List[dict]:
    """Load tasks from JSON file"""
    if os.path.exists(DB_FILE):
        with open(DB_FILE, 'r', encoding='utf-8') as f:
            data = json.load(f)
            return data.get('tasks', [])
    return []

def save_tasks(tasks: List[dict]) -> None:
    """Save tasks to JSON file"""
    with open(DB_FILE, 'w', encoding='utf-8') as f:
        json.dump({'tasks': tasks}, f, ensure_ascii=False, indent=2)

def get_next_id(tasks: List[dict]) -> int:
    """Get the next available ID"""
    if not tasks:
        return 1
    return max(task['id'] for task in tasks) + 1

# Routes
@app.get("/")
async def root():
    return {"message": "Task Management API", "version": "1.0.0"}

@app.get("/api/tasks", response_model=List[Task])
async def get_tasks():
    """Get all tasks"""
    tasks = load_tasks()
    return tasks

@app.get("/api/tasks/{task_id}", response_model=Task)
async def get_task(task_id: int):
    """Get a single task by ID"""
    tasks = load_tasks()
    task = next((t for t in tasks if t['id'] == task_id), None)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@app.post("/api/tasks", response_model=Task)
async def create_task(task_data: TaskCreate):
    """Create a new task"""
    tasks = load_tasks()
    
    new_task = {
        'id': get_next_id(tasks),
        'title': task_data.title,
        'description': task_data.description or '',
        'priority': task_data.priority,
        'category': task_data.category,
        'important': task_data.important,
        'completed': False,
        'createdAt': datetime.now().isoformat(),
        'updatedAt': datetime.now().isoformat()
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    
    return new_task

@app.put("/api/tasks/{task_id}", response_model=Task)
async def update_task(task_id: int, task_data: TaskUpdate):
    """Update a task"""
    tasks = load_tasks()
    task_index = next((i for i, t in enumerate(tasks) if t['id'] == task_id), None)
    
    if task_index is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    task = tasks[task_index]
    
    # Update fields
    if task_data.title is not None:
        task['title'] = task_data.title
    if task_data.description is not None:
        task['description'] = task_data.description
    if task_data.priority is not None:
        task['priority'] = task_data.priority
    if task_data.category is not None:
        task['category'] = task_data.category
    if task_data.important is not None:
        task['important'] = task_data.important
    if task_data.completed is not None:
        task['completed'] = task_data.completed
    
    task['updatedAt'] = datetime.now().isoformat()
    
    tasks[task_index] = task
    save_tasks(tasks)
    
    return task

@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: int):
    """Delete a task"""
    tasks = load_tasks()
    task_index = next((i for i, t in enumerate(tasks) if t['id'] == task_id), None)
    
    if task_index is None:
        raise HTTPException(status_code=404, detail="Task not found")
    
    deleted_task = tasks.pop(task_index)
    save_tasks(tasks)
    
    return {"message": "Task deleted successfully", "id": deleted_task['id']}

@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
