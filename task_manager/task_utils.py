from datetime import datetime

# Import validation functions
from task_manager.validation import (
    validate_task_title,
    validate_task_description,
    validate_due_date,
)

# Define tasks list
tasks = []


# Implement add_task function
def add_task(title, description, due_date):
    """Validate the details and add a new task. Raises ValueError on bad input."""
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)

    task = {
        "title": title.strip(),
        "description": description.strip(),
        "due_date": due_date.strip(),
        "completed": False,
    }
    tasks.append(task)
    print("Task added successfully!")


# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    """Mark the task at the given list index (starting at 0) as complete."""
    if not 0 <= index < len(tasks):
        raise ValueError("There is no task with that number.")
    if tasks[index]["completed"]:
        raise ValueError("That task is already complete.")

    tasks[index]["completed"] = True
    print("Task marked as complete!")


# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    """Print every task that is not yet complete."""
    pending = [
        (number, task)
        for number, task in enumerate(tasks, start=1)
        if not task["completed"]
    ]

    if not pending:
        print("No pending tasks.")
        return

    print("Pending tasks:")
    for number, task in pending:
        print(f"{number}. {task['title']} (due {task['due_date']})")
        print(f"   {task['description']}")


# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    """Return the percentage of tasks that are complete (0 if there are none)."""
    if not tasks:
        progress = 0.0
    else:
        completed = sum(task["completed"] for task in tasks)
        progress = completed / len(tasks) * 100
    return progress