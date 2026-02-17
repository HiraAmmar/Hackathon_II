"""Console interface for the Evolution of Todo application."""

from src.models.task import TaskStatus
from src.services.task_store import TaskStore

store = TaskStore()


def display_menu() -> None:
    """Display the main menu with numbered options."""
    print("=============================")
    print("     TODO APP - Main Menu")
    print("=============================")
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Toggle Task Status")
    print("4. Update Task")
    print("5. Delete Task")
    print("6. Exit")
    print("=============================")


def add_task() -> None:
    """Prompt user for title and description, then add a new task."""
    print("\n--- Add New Task ---")
    title = input("Title: ")
    if not title.strip():
        print("Title cannot be empty.")
        return
    description = input("Description (press Enter to skip): ")
    task = store.add(title, description)
    print(f"\nTask added successfully! (ID: {task.id})")


def view_tasks() -> None:
    """Display all tasks in a formatted table."""
    tasks = store.list_all()
    if not tasks:
        print("\nNo tasks yet. Add one!")
        return
    print("\n--- Your Tasks ---")
    print("ID  | Status | Title")
    print("----|--------|------------------")
    for task in tasks:
        status = "[X]" if task.status == TaskStatus.COMPLETE else "[ ]"
        print(f"{task.id:<4}| {status:<7}| {task.title}")


def toggle_task() -> None:
    """Prompt for task ID and toggle its completion status."""
    print("\n--- Toggle Task Status ---")
    raw = input("Enter task ID: ")
    try:
        task_id = int(raw)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    try:
        task = store.toggle(task_id)
        status_text = "COMPLETE" if task.status == TaskStatus.COMPLETE else "INCOMPLETE"
        print(f"\nTask '{task.title}' marked as {status_text}.")
    except ValueError as e:
        print(str(e))


def update_task() -> None:
    """Prompt for task ID and update its title and/or description."""
    print("\n--- Update Task ---")
    raw = input("Enter task ID: ")
    try:
        task_id = int(raw)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    task = store.get(task_id)
    if task is None:
        print(f"Task with ID {task_id} not found.")
        return
    print(f"Current title: {task.title}")
    new_title = input("New title (press Enter to keep current): ")
    print(f"Current description: {task.description}")
    new_description = input("New description (press Enter to keep current): ")
    title_arg = new_title if new_title.strip() else None
    desc_arg = new_description if new_description != "" else None
    if new_title and not new_title.strip():
        print("Title cannot be empty.")
        return
    try:
        store.update(task_id, title=title_arg, description=desc_arg)
        print("\nTask updated successfully!")
    except ValueError as e:
        print(str(e))


def delete_task() -> None:
    """Prompt for task ID and delete the task."""
    print("\n--- Delete Task ---")
    raw = input("Enter task ID: ")
    try:
        task_id = int(raw)
    except ValueError:
        print("Invalid input. Please enter a number.")
        return
    try:
        task = store.delete(task_id)
        print(f"\nTask '{task.title}' deleted.")
    except ValueError as e:
        print(str(e))


def main() -> None:
    """Run the main menu loop until the user exits."""
    handlers = {
        "1": add_task,
        "2": view_tasks,
        "3": toggle_task,
        "4": update_task,
        "5": delete_task,
    }
    try:
        while True:
            display_menu()
            choice = input("Choose an option (1-6): ")
            if choice == "6":
                print("Goodbye!")
                break
            handler = handlers.get(choice)
            if handler:
                handler()
            else:
                print("Invalid option. Please choose 1-6.")
            print()
    except KeyboardInterrupt:
        print("\nGoodbye!")
