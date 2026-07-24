# Create a Python CLI To-Do application
# Store tasks with ID, description, and status (pending/completed)
import json

tasks = []

def load_tasks():
    global tasks
    try:
        with open("tasks.json", "r") as f:
            tasks = json.load(f)
    except FileNotFoundError:
        tasks = []

def save_tasks():
    with open("tasks.json", "w") as f:
        json.dump(tasks, f)

# Create a function to add a new task
def add_task(description):
    task_id = max([task["id"] for task in tasks], default=0) + 1
    task = {
        "id": task_id,
        "description": description,
        "status": "pending"
    }
    tasks.append(task)
    save_tasks()
    print(f"Task added successfully with ID {task_id}.")

# Create a function to list all tasks
def list_tasks():
    if not tasks:
        print("No tasks found.")
        return
    for task in tasks:
        print(f"ID: {task['id']}, Description: {task['description']}, Status: {task['status']}")

# Create a function to mark a task as completed
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "completed"
            save_tasks()
            print(f"Task ID {task_id} marked as completed.")
            return
    print(f"Task ID {task_id} not found.")

# Create a function to delete a task
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]
    save_tasks()
    print(f"Task ID {task_id} deleted.")

# Create a function to display the menu and handle user input 
def display_menu():
    print("\n--- To-Do List ---")
    print("1. Add Task")
    print("2. List Tasks")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")

# Main function to run the CLI application
def main():
    load_tasks()
    while True:
        display_menu()
        choice = input("Enter your choice: ")
        if choice == "1":
            description = input("Enter task description: ")
            add_task(description)
        elif choice == "2":
            list_tasks()
        elif choice == "3":
            task_id = int(input("Enter task ID to complete: "))
            complete_task(task_id)
        elif choice == "4":
            task_id = int(input("Enter task ID to delete: "))
            delete_task(task_id)
        elif choice == "5":
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()

if __name__ == "__main__":
    main()

