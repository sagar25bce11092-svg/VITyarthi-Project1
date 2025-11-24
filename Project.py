#To-Do List Application

tasks = []

def show_menu():
    print("\n---- TO-DO LIST MENU ----")
    print("1. Adding the task")
    print("2. Viewing the tasks")
    print("3. Marking the task as completed")
    print("4. deleting the task")
    print("5. Exiting")

while True:
    show_menu()
    choice = input("Enter your choice (1-5): ")

    # 1. Adding the tasks
    if choice == "1":
        task = input("Enter the task: ")
        tasks.append({"task": task, "completed": False})
        print("Task added successfully.")

    # 2. Viewing the tasks
    elif choice == "2":
        if not tasks:
            print("No tasks found.")
        else:
            print("\n---- YOUR TASKS ----")
            for i, t in enumerate(tasks):
                status = "Completed" if t["completed"] else "Pending"
                print(f"{i+1}. {t['task']}   --> {status}")

    # 3. Marking the task as completed
    elif choice == "3":
        if not tasks:
            print("No tasks to update.")
        else:
            task_num = int(input("Enter task number to mark as completed: "))
            if 1 <= task_num <= len(tasks):
                tasks[task_num-1]["completed"] = True
                print("Task marked as completed!")
            else:
                print("Invalid task number.")

    # 4. Deleting the task
    elif choice == "4":
        if not tasks:
            print("No tasks to delete.")
        else:
            task_num = int(input("Enter task number to delete: "))
            if 1 <= task_num <= len(tasks):
                deleted = tasks.pop(task_num-1)
                print(f"Deleted task: {deleted['task']}")
            else:
                print("Invalid task number.")

    # 5. Exiting
    elif choice == "5":
        print("Exiting To-Do List.")
        break

    else:
        print("Invalid choice, please try again.")