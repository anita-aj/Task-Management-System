# Import functions from task_manager.task_utils package
from task_manager.task_utils import (
    tasks,
    add_task,
    mark_task_as_complete,
    view_pending_tasks,
    calculate_progress,
)


# Define the main function
def main():
    while True:
        print("\nTask Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            try:
                add_task(title, description, due_date)
            except ValueError as error:
                print(f"Error: {error}")
        elif choice == "2":
            if not tasks or all(task["completed"] for task in tasks):
                print("No pending tasks.")
                continue
            view_pending_tasks()
            number = input("Enter the number of the task to complete: ").strip()
            try:
                index = int(number) - 1
            except ValueError:
                print("Error: Please enter a whole number.")
                continue
            try:
                mark_task_as_complete(index)
            except ValueError as error:
                print(f"Error: {error}")
        elif choice == "3":
            view_pending_tasks()
        elif choice == "4":
            print(f"Progress: {calculate_progress():.1f}% of tasks complete")
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()