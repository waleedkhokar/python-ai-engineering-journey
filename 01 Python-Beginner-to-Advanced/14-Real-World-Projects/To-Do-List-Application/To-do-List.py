tasks = []
completed_tasks = 0

def show_progress():
    total_tasks = len(tasks) + completed_tasks
    if total_tasks == 0:
        print("\nProgress: No tasks added yet.")
        return
    progress = (completed_tasks / total_tasks) * 100
    bar_length = 20
    filled_length = int(bar_length * completed_tasks / total_tasks)
    bar = "#" * filled_length + "-" * (bar_length - filled_length)
    print(f"\nProgress: [{bar}] {progress:.1f}%")
    print(f"Completed: {completed_tasks}/{total_tasks} tasks")

while True:
    print("\n===== TO-DO LIST APPLICATION =====")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Complete a task")
    print("4. Exit")
    choice = input("Enter your choice (1-4): ")
    if choice == "1":
        task = input("Enter your task: ").strip()
        if task:
            tasks.append(task)
            print("Task added successfully!")
        else:
            print("Task cannot be empty.")
    elif choice == "2":
        if len(tasks) == 0:
            print("\nNo pending tasks.")
        else:
            print("\nYour Pending Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
        show_progress()
    elif choice == "3":
        if len(tasks) == 0:
            print("No pending tasks to complete.")
        else:
            print("\nYour Pending Tasks:")
            for i, task in enumerate(tasks, start=1):
                print(f"{i}. {task}")
            try:
                task_number = int(input("Enter the task number to complete: "))
                if 1 <= task_number <= len(tasks):
                    completed_task = tasks.pop(task_number - 1)
                    completed_tasks += 1
                    print(f"Task completed: {completed_task}")
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")
        show_progress()
    elif choice == "4":
        print("Goodbye! Keep completing your tasks.")
        break
    else:
        print("Invalid choice. Please select 1, 2, 3, or 4.")
