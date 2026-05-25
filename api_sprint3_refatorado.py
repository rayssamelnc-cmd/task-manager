from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from typing import Optional, Literal

app = FastAPI()

tasks = []
next_id = 1

TaskStatus = Literal["To Do", "In Progress", "Completed"]

class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)
    description: str
    status: TaskStatus = "To Do"

class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[TaskStatus] = None

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str
    status: TaskStatus


@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    status: Optional[TaskStatus] = Query(None), 
    search: Optional[str] = Query(None)
):
    result = tasks

    if status:
        result = [t for t in result if t["status"] == status]

    if search:
        result = [t for t in result if search.lower() in t["title"].lower()]

    return result


@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate):
    global next_id

    task_dict = task.model_dump()
    task_dict["id"] = next_id
    next_id += 1

    tasks.append(task_dict)
    return task_dict


@app.patch("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task: TaskUpdate):
    for t in tasks:
        if t["id"] == task_id:
            update_data = task.model_dump(exclude_unset=True)

            for key, value in update_data.items():
                t[key] = value

            return t

    raise HTTPException(status_code=404, detail="Tarefa não encontrada")


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for t in tasks:
        if t["id"] == task_id:
            tasks.remove(t)
            return {"msg": "Tarefa deletada"}

    raise HTTPException(status_code=404, detail="Tarefa não encontrada")