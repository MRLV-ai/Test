# todo.py - A simple command-line to-do list manager
# Each task is stored as a dictionary with two keys:
#   "description" - the text of the task
#   "completed"   - boolean tracking whether the task is done

# ---------------------------------------------------------------------------
# Task list: lives in memory for the duration of the session
# ---------------------------------------------------------------------------
tasks = []


# ---------------------------------------------------------------------------
# Display helpers
# ---------------------------------------------------------------------------

def print_menu():
    """Print the main menu options."""
    print("\n===== To-Do List Manager =====")
    print("1. Add task")
    print("2. View tasks")
    print("3. Mark task complete")
    print("4. Delete task")
    print("5. Quit")
    print("==============================")


def display_tasks():
    """Print every task with its index, status, and description.

    Returns True if there are tasks to act on, False if the list is empty.
    """
    if not tasks:
        print("\n  (no tasks yet)")
        return False

    print()
    for i, task in enumerate(tasks, start=1):
        # Show a checkmark for completed tasks, empty brackets otherwise
        status = "[X]" if task["completed"] else "[ ]"
        print(f"  {i}. {status} {task['description']}")
    print()
    return True


# ---------------------------------------------------------------------------
# Core actions
# ---------------------------------------------------------------------------

def add_task():
    """Prompt the user for a description and append a new task."""
    description = input("\nEnter task description: ").strip()

    # Ignore empty input
    if not description:
        print("  No task added — description cannot be empty.")
        return

    tasks.append({"description": description, "completed": False})
    print(f"  Added: \"{description}\"")


def view_tasks():
    """Show all current tasks (or a message if there are none)."""
    print("\n--- Your Tasks ---")
    display_tasks()


def mark_complete():
    """Let the user pick a task by number and toggle it to completed."""
    print("\n--- Mark Task Complete ---")
    if not display_tasks():
        return  # nothing to mark

    # Read the user's choice and validate it
    try:
        choice = int(input("Enter task number to mark complete: "))
    except ValueError:
        print("  Invalid input — please enter a number.")
        return

    # Convert 1-based user input to 0-based index
    index = choice - 1
    if index < 0 or index >= len(tasks):
        print("  Invalid task number.")
        return

    if tasks[index]["completed"]:
        print(f"  Task {choice} is already marked complete.")
    else:
        tasks[index]["completed"] = True
        print(f"  Task {choice} marked as complete.")


def delete_task():
    """Let the user pick a task by number and remove it from the list."""
    print("\n--- Delete Task ---")
    if not display_tasks():
        return  # nothing to delete

    try:
        choice = int(input("Enter task number to delete: "))
    except ValueError:
        print("  Invalid input — please enter a number.")
        return

    index = choice - 1
    if index < 0 or index >= len(tasks):
        print("  Invalid task number.")
        return

    # Pop the task and confirm removal
    removed = tasks.pop(index)
    print(f"  Deleted: \"{removed['description']}\"")


# ---------------------------------------------------------------------------
# Main loop
# ---------------------------------------------------------------------------

def main():
    """Run the interactive menu loop until the user quits."""
    print("\nWelcome to the To-Do List Manager!")
    print("Use the menu below to manage your tasks.")

    while True:
        print_menu()
        choice = input("Select an option (1-5): ").strip()

        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            mark_complete()
        elif choice == "4":
            delete_task()
        elif choice == "5":
            print("\nGoodbye! Your tasks were not saved.\n")
            break
        else:
            print("  Invalid option — please enter a number between 1 and 5.")


# Entry point — only run when executed directly (not when imported)
if __name__ == "__main__":
    main()
