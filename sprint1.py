# Lista onde todas as tarefas serão guardadas
tasks = []

# Variável que serve como contador para gerar IDs únicos
next_id = 1


# Função para criar uma nova tarefa
def create_task(): 
    global next_id  # permite usar e alterar o next_id global

    # Pede os dados da tarefa
    title = input("Title: ")
    description = input("Description: ")

    # Pede o status da tarefa
    status = input("Status (To Do / In Progress / Completed): ")

    # Validação: só aceita esses 3 status
    while status not in ["To Do", "In Progress", "Completed"]:
        print("Invalid status!")
        status = input("Status (To Do / In Progress / Completed): ")

    # Cria a tarefa como um dicionário
    task = {
        "id": next_id,  # ID único
        "title": title,
        "description": description,
        "status": status
    }

    # Adiciona a tarefa na lista
    tasks.append(task)

    # Incrementa o ID para a próxima tarefa
    next_id += 1


# Função para listar todas as tarefas
def list_tasks():
    # Se não tiver nenhuma tarefa
    if not tasks:
        print("No tasks found.")
        return  # sai da função

    # Percorre todas as tarefas
    for task in tasks:
        print("\n----------------")
        print("ID:", task["id"])
        print("Title:", task["title"])
        print("Description:", task["description"])
        print("Status:", task["status"])


# Função para atualizar uma tarefa existente
def update_task():
    # Pede o ID da tarefa
    task_id = int(input("Enter task ID to update: "))

    # Procura a tarefa pelo ID
    for task in tasks:
        if task["id"] == task_id:

            # Pede novos dados (pode deixar vazio)
            title = input("New title (leave blank to keep): ")
            description = input("New description (leave blank to keep): ")
            status = input("New status (To Do / In Progress / Completed): ")

            # Só atualiza se o usuário digitou algo
            if title:
                task["title"] = title

            if description:
                task["description"] = description

            # Atualiza o status apenas se for válido
            if status in ["To Do", "In Progress", "Completed"]:
                task["status"] = status

            print("Task updated!")
            return  # encerra a função

    # Se não encontrar o ID
    print("Task not found.")


# Função para deletar uma tarefa
def delete_task():
    # Pede o ID da tarefa
    task_id = int(input("Enter task ID to delete: "))

    # Procura a tarefa
    for task in tasks:
        if task["id"] == task_id:
            tasks.remove(task)  # remove da lista
            print("Task deleted!")
            return

    # Caso não encontre
    print("Task not found.")


# Variável que controla o funcionamento do programa
running = True


# Loop principal (menu do sistema)
while running:
    print("\n=== TASK MANAGER ===")
    print("1 - Create task")
    print("2 - List tasks")
    print("3 - Update task")
    print("4 - Delete task")
    print("0 - Exit")

    # Usuário escolhe uma opção
    option = input("Choose: ")

    # Executa a função de acordo com a opção
    if option == "1":
        create_task()

    elif option == "2":
        list_tasks()

    elif option == "3":
        update_task()

    elif option == "4":
        delete_task()

    elif option == "0":
        running = False  # encerra o programa

    else:
        print("Invalid option")  # opção inválida