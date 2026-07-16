# Task API - A simple FastAPI CRUD project for creating, reading, updating, and deleting to-do tasks.
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Task API",
    description="A simple CRUD API for managing to-do tasks.",
    version="1.0"
)

class TaskCreate(BaseModel):
    title: str

class TaskUpdate(BaseModel):
    title: str
    done: bool

@app.get("/", description="Shows information about the Task API")
def home():
    return {
        "name": "Task API",
        "version": "1.0",
        "endpoints": ["/tasks"],
    }

@app.get("/health", description="Check if the API is running")
def health():
    return {"status": "ok"}

tasks = [
    {"id": 1, "title": "Learn FastAPI", "done": False},
    {"id": 2, "title": "Learn CRUD", "done": False},
    {"id": 3, "title": "Do Assignment", "done": False}
]

@app.get("/tasks", description="Return all tasks")
def get_tasks():
    return tasks

@app.get("/tasks/{id}", description="Return one task by ID")
def get_task(id: int):
    for task in tasks:
        if task["id"] == id:
            return task

    raise HTTPException(status_code=404, detail=f"Task {id} not found")

@app.post("/tasks", status_code=201, description="Create a new task")
def create_task(task: TaskCreate):
    if not task.title.strip():
        raise HTTPException(status_code=400, detail="Bad Request")

    new_task = {
        "id": len(tasks) + 1,
        "title": task.title,
        "done": False
    }

    tasks.append(new_task)

    return {
        "message": "You successfully created a task!",
        "task": new_task
    }

@app.put("/tasks/{id}", description="Update an existing task")
def update_task(id: int, update_task: TaskUpdate):
    if not update_task.title.strip():
        raise HTTPException(status_code=400, detail="Empty/Invalid body")

    for task in tasks:
        if task["id"] == id:
            task["title"] = update_task.title
            task["done"] = update_task.done
            return task

    raise HTTPException(status_code=404, detail="Unknown ID")

@app.delete("/tasks/{id}", status_code=204, description="Delete a task")
def delete_task(id: int):
    for task in tasks:
        if task["id"] == id:
            tasks.remove(task)
            return

    raise HTTPException(status_code=404, detail="Unknown Task")