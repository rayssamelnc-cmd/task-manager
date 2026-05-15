from fastapi import FastAPI, HTTPException

app = FastAPI()

tasks = []
next_id = 1
VALID_STATUS = ["To Do", "In Progress", "Completed"]

class Task:
    def __init__(self, title: str, description: str, status: str):
        self.id = None
        self.title = title
        self.description = description
        self.status = status

@app.get("/tasks")
def get_tasks():
    return [t.__dict__ for t in tasks]

@app.post("/tasks")
def create_task(task: Task):
    global next_id
    if task.status not in VALID_STATUS:
        raise HTTPException(400, "Status inválido")
    task.id = next_id
    next_id += 1
    tasks.append(task)
    return task.__dict__

@app.patch("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    for t in tasks:
        if t.id == task_id:
            if task.title is not None:
                t.title = task.title
            if task.description is not None:
                t.description = task.description
            if task.status in VALID_STATUS:
                t.status = task.status
            return t.__dict__
    raise HTTPException(404, "Tarefa não encontrada")

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    for t in tasks:
        if t.id == task_id:
            tasks.remove(t)
            return {"msg": "Tarefa deletada"}
    raise HTTPException(404, "Tarefa não encontrada")