from fastapi import APIRouter, HTTPException
from typing import List
from .schemas import Task, TaskCreate

router = APIRouter()

# In-memory storage
tasks: List[Task] = []
next_id = 1

@router.get("/tasks", response_model=List[Task])
def get_tasks():
    return tasks

@router.post("/tasks", response_model=Task)
def create_task(task: TaskCreate):
    global next_id

    new_task = Task(
        id=next_id,
        title=task.title,
        description=task.description,
        completed=False
    )

    tasks.append(new_task)
    next_id += 1

    return new_task

@router.get("/tasks/{task_id}", response_model=Task)
def get_task(task_id: int):
    for task in tasks:
        if task.id == task_id:
            return task
        
    raise HTTPException(status_code=404, detail="Task not found")

@router.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    global tasks

    tasks = [task for task in tasks if task.id != task_id]

    return {"message": "Task deleted"}