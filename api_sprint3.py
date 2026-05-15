from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
from typing import Optional

app = FastAPI()

tasks = []
next_id = 1

# Modelo Pydantic
class Task(BaseModel):
    title: str
    description: str

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None

@app.get("/tasks")
def get_tasks():
    return tasks  # 200 OK implícito

@app.post("/tasks", status_code=status.HTTP_201_CREATED)
def create_task(task: Task):
    global next_id
    task_dict = task.dict()
    task_dict["id"] = next_id
    next_id += 1
    tasks.append(task_dict)
    return task_dict  # 201 Created

@app.patch("/tasks/{task_id}")
def update_task(task_id: int, task: TaskUpdate):
    for t in tasks:
        if t["id"] == task_id:
            if task.title is not None:
                t["title"] = task.title
            if task.description is not None:
                t["description"] = task.description
            return t  # 200 OK
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")

@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            tasks.remove(t)
            return  # 204 No Content
    raise HTTPException(status_code=404, detail="Tarefa não encontrada")