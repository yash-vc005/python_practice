# --- Define your functions first ---

def add_task(task_list):
    """Asks the user for a task and adds it to the list."""
    task = input("Enter the task description: ")
    task_list.append(task)
    print(f"Success! Task '{task}' has been added.")

def view_tasks(task_list):
    """Displays all the tasks in the list."""
    print("\n--- Your To-Do List ---")
    if not task_list: # Checks if the list is empty
        print("Your to-do list is empty.")
    else:
        # Enumerate gives us both the index and the item
        for index, task in enumerate(task_list):
            print(f"{index + 1}. {task}")
    print("-----------------------")


# --- Main program loop ---

tasks = [] # The list lives in the main part of the program

while True:
    print("\nWhat would you like to do?")
    print("1. Add a task")
    print("2. View all tasks")
    print("3. Exit the program")

    choice = input("Enter your choice (1/2/3): ")

    if choice == '1':
        # Call the add_task function, passing the 'tasks' list to it
        add_task(tasks)
    elif choice == '2':
        # Call the view_tasks function, passing the 'tasks' list to it
        view_tasks(tasks)
    elif choice == '3':
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter 1, 2, or 3.")