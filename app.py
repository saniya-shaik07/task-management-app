
def task():
    # Store all tasks in a list
    tasks = []

    # Load previously saved tasks
    try:
        with open("tasks.txt", "r", encoding="utf-8") as file:
            for line in file:
                tasks.append(line.strip())

    except FileNotFoundError:
        pass

    # Display the welcome message
    print("---- WELCOME TO THE TASK MANAGEMENT APP ----")

    # Ask for initial tasks only if no tasks are saved
    if not tasks:
        try:
            total_task = int(input("Enter how many tasks you want to add = "))

            if total_task < 0:
                print("Please enter a positive number.")
                total_task = 0

            for i in range(1, total_task + 1):
                task_name = input(f"Enter task {i} = ")
                tasks.append(task_name)

        except ValueError:
            print("Please enter a valid number.")

    # Display the current tasks
    print(f"Today's tasks are\n{tasks}")

    # Keep showing the menu until the user exits
    while True:
        try:
            operation = int(input(
                "\nEnter\n"
                "1 - Add\n"
                "2 - Update\n"
                "3 - Delete\n"
                "4 - View\n"
                "5 - Exit\n"
                "Choose an option = "
            ))

            # Add a new task
            if operation == 1:
                add = input("Enter task you want to add = ")

                tasks.append(add)

                print(f"Task '{add}' has been successfully added.")

            # Update an existing task
            elif operation == 2:
                updated_val = input("Enter the task name you want to update = ")

                if updated_val in tasks:
                    up = input("Enter new task = ")

                    ind = tasks.index(updated_val)
                    tasks[ind] = up

                    print(f"Updated task '{updated_val}' to '{up}'.")

                else:
                    print("Task not found.")

            # Delete an existing task
            elif operation == 3:
                del_val = input("Which task do you want to delete = ")

                if del_val in tasks:
                    ind = tasks.index(del_val)
                    del tasks[ind]

                    print(f"Task '{del_val}' has been deleted.")

                else:
                    print("Task not found.")

            # Display all current tasks
            elif operation == 4:
                if tasks:
                    print("\nYour current tasks:")

                    for i, item in enumerate(tasks, start=1):
                        print(f"{i}. {item}")

                else:
                    print("No tasks available.")

            # Save tasks and exit
            elif operation == 5:
                print("Closing the program...")
                break

            # Handle invalid menu options
            else:
                print("Invalid input. Please enter a number from 1 to 5.")

            # Save the updated task list
            with open("tasks.txt", "w", encoding="utf-8") as file:
                for item in tasks:
                    file.write(item + "\n")

        except ValueError:
            print("Invalid input. Please enter a valid number.")

    # Save tasks before closing the program
    with open("tasks.txt", "w", encoding="utf-8") as file:
        for item in tasks:
            file.write(item + "\n")


# Run the application
task()
