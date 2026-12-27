from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Task Tracker API", version="1.0.0")

class TaskCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    completed: bool = False

class Task(TaskCreate):
    id: int

tasks: dict[int, Task] = {}
next_id = 1

@app.get('/tasks', response_model=list[Task])
def list_tasks():
    """Return all tasks currently stored in memory."""
    return list(tasks.values())

@app.post('/tasks', response_model=Task, status_code=201)
def create_task(payload: TaskCreate):
    """Create a task and assign a numeric ID."""
    global next_id
    task = Task(id=next_id, **payload.model_dump())
    tasks[next_id] = task
    next_id += 1
    return task

@app.get('/tasks/{task_id}', response_model=Task)
def get_task(task_id: int):
    """Return a task by ID, or 404 if it does not exist."""
    if task_id not in tasks:
        raise HTTPException(status_code=404, detail='Task not found')
    return tasks[task_id]
