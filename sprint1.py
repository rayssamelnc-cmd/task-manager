tasks = []
next_id = 1

VALID_STATUS = ["To Do", "In Progress", "Completed"]


def find_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            return task
    return None


def create_task():
    global next_id

    title = input("Title: ")
    description = input("Description: ")
    status = input("Status (To Do / In Progress / Completed): ")

    while status not in VALID_STATUS:
        print("Invalid status!")
        status = input("Status (To Do / In Progress / Completed): ")

    tasks.append({
        "id": next_id,
        "title": title,
        "description": description,
        "status": status
    })

    next_id += 1
    print("Task created!")


def list_tasks():
    if len(tasks) == 0:
        print("No tasks found.")
        return

    for task in tasks:
        print("\n----------------")
        print("ID:", task["id"])
        print("Title:", task["title"])
        print("Description:", task["description"])
        print("Status:", task["status"])


def update_task():
    task_id = int(input("Enter task ID to update: "))
    task = find_task(task_id)

    if task is None:
        print("Task not found.")
        return

    title = input("New title (leave blank to keep): ")
    description = input("New description (leave blank to keep): ")
    status = input("New status (To Do / In Progress / Completed): ")

    if title != "":
        task["title"] = title

    if description != "":
        task["description"] = description

    if status in VALID_STATUS:
        task["status"] = status

    print("Task updated!")


def delete_task():
    task_id = int(input("Enter task ID to delete: "))
    task = find_task(task_id)

    if task is None:
        print("Task not found.")
        return

    tasks.remove(task)
    print("Task deleted!")


def menu():
    option = ""

    while option != "0":
        print("\n=== TASK MANAGER ===")
        print("1 - Create task")
        print("2 - List tasks")
        print("3 - Update task")
        print("4 - Delete task")
        print("0 - Exit")

        option = input("Choose: ")

        if option == "1":
            create_task()

        elif option == "2":
            list_tasks()

        elif option == "3":
            update_task()

        elif option == "4":
            delete_task()

        elif option == "0":
            print("Exiting...")

        else:
            print("Invalid option")


menu()