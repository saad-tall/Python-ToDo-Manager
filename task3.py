import os

FILE_NAME = "tasks.txt"

def load_tasks():
    tasks = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            for line in file:
                task, status = line.strip().rsplit(",", 1)
                tasks.append({"task": task, "completed": status == "True"})
    return tasks

def save_tasks(tasks):
    with open(FILE_NAME, "w") as file:
        for t in tasks:
            file.write(f"{t['task']},{t['completed']}\n")

def display_tasks(tasks):
    if not tasks:
        print("No tasks found.")
    else:
        for i, t in enumerate(tasks, start=1):
            status = "✅" if t["completed"] else "❌"
            print(f"{i}. {t['task']} [{status}]")

def add_task(tasks):
    task = input("Enter a new task: ")
    tasks.append({"task": task, "completed": False})

def delete_task(tasks):
    display_tasks(tasks)
    index = int(input("Enter task number to delete: ")) - 1
    if 0 <= index < len(tasks):
        del tasks[index]

def mark_complete(tasks):
    display_tasks(tasks)
    index = int(input("Enter task number to mark complete: ")) - 1
    if 0 <= index < len(tasks):
        tasks[index]["completed"] = True

def main():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. View Tasks")
        print("2. Add Task")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            display_tasks(tasks)
        elif choice == "2":
            add_task(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            mark_complete(tasks)
        elif choice == "5":
            save_tasks(tasks)
            print("Tasks saved. Goodbye!")
            break
        else:
            print("Invalid option. Try again.")

if __name__ == "__main__":
    main()