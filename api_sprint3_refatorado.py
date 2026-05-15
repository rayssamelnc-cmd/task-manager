#fastAPI cria aplicações web, http permite enviar erros quando algo nao da certo
from fastapi import FastAPI, HTTPException 

app = FastAPI() #inicializa a api

tasks = []
next_id = 1
VALID_STATUS = ["To Do", "In Progress", "Completed"] 

class Task:
    def __init__(self, title, description, status):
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
            t.title = task.title or t.title
            t.description = task.description or t.description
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
    raise HTTPException(404, "Tarefa não encontrada")# Classe que representa uma tarefa
class Task:
    def __init__(self, title, description, status):
        self.id = None  # O ID vai ser atribuído quando a tarefa for criada
        self.title = title  # Título da tarefa
        self.description = description  # Descrição detalhada
        self.status = status  # Status da tarefa, deve estar em VALID_STATUS

# Rota GET /tasks: retorna todas as tarefas
@app.get("/tasks")
def get_tasks():
    # Converte cada objeto Task para dicionário pra poder enviar como JSON
    return [t.__dict__ for t in tasks]

# Rota POST /tasks: cria uma nova tarefa
@app.post("/tasks")
def create_task(task: Task):
    global next_id
    # Verifica se o status enviado é válido; se não, retorna erro 400
    if task.status not in VALID_STATUS:
        raise HTTPException(400, "Status inválido")
    # Atribui ID único à tarefa
    task.id = next_id
    next_id += 1
    # Adiciona a tarefa à lista
    tasks.append(task)
    # Retorna a tarefa criada em formato JSON
    return task.__dict__

# Rota PATCH /tasks/{task_id}: atualiza parcialmente uma tarefa existente
@app.patch("/tasks/{task_id}")
def update_task(task_id: int, task: Task):
    # Procura a tarefa pelo ID
    for t in tasks:
        if t.id == task_id:
            # Atualiza título e descrição se forem enviados, senão mantém os antigos
            t.title = task.title or t.title
            t.description = task.description or t.description
            # Atualiza status se for válido
            if task.status in VALID_STATUS:
                t.status = task.status
            # Retorna a tarefa atualizada em JSON
            return t.__dict__
    # Se a tarefa não for encontrada, retorna erro 404
    raise HTTPException(404, "Tarefa não encontrada")

# Rota DELETE /tasks/{task_id}: remove uma tarefa
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int):
    # Procura a tarefa pelo ID
    for t in tasks:
        if t.id == task_id:
            # Remove da lista de tarefas
            tasks.remove(t)
            # Retorna mensagem de sucesso
            return {"msg": "Tarefa deletada"}
    # Se a tarefa não existir, retorna erro 404
    raise HTTPException(404, "Tarefa não encontrada")