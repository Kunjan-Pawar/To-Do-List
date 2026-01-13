def task():
    tasks = []
    print("Welcome to the Todo List App!")
    total_tasks = int(input("How many tasks would you like to add? "))
    for i in range(1, total_tasks + 1):
        task = input(f"Enter task {i}: ")
        tasks.append(task)
    print("Tasks added successfully!")
    print("Your Todo List:")
    for i, t in enumerate(tasks, 1):
        print(f"  {i}. {t}")

    while True:
        try:    
            operation = int(input("Choose an operation -\n 1: Add Task\n 2: Remove Task\n 3: Update Task\n 4: View Tasks\n 5: Exit: "))
            if operation == 1:
                new_task = input("Enter the new task: ")
                tasks.append(new_task)
                print(f"Task '{new_task}' added.")
            elif operation == 2:
                remove_task = input("Enter the task to remove: ")
                if remove_task in tasks:
                    tasks.remove(remove_task)
                    print(f"Task '{remove_task}' removed.")
                else:
                    print(f"Task '{remove_task}' not found.")
            elif operation == 3:
                old_task = input("Enter the task to update: ")
                if old_task in tasks:
                    new_task = input("Enter the new task: ")
                    index = tasks.index(old_task)
                    tasks[index] = new_task
                    print(f"Task '{old_task}' updated to '{new_task}'.")
                else:
                    print(f"Task '{old_task}' not found.")
            elif operation == 4:
                print("Your Todo List:")
                for i, task in enumerate(tasks, 1):
                    print(f"  {i}. {task}")
            elif operation == 5:
                print("Exiting the Todo List App. Goodbye!")
                break
            else:
                print("Invalid operation.")
        except ValueError:
            print("Invalid input. Please enter a number corresponding to the operation.")

task()