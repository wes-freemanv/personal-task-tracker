print("Welcome to Personal Task Tracker!")

import json

tasks = []

with open("Tasks.txt", "r") as file:
    contents = file.read()

try:
    tasks = json.loads(contents)

except json.JSONDecodeError:
    tasks = [
        {"name": line.strip(), "completed": False} for line in contents.splitlines() 
        if line.strip()
    ]

    with open("Tasks.txt", "w") as file:
        json.dump(tasks, file, indent=4)


while True:
    print("\n===== PERSONAL TASK TRACKER =====")
    print("1. View tasks")
    print("2. Add a task")
    print("3. Mark a task completed")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        print("\nYour Task List:")

        for number, task in enumerate(tasks, start=1):
            if task["completed"]:
                status = "[x]"
            else:
                status ="[ ]"

            print(f"{number}. {status} {task['name']}")

    elif choice == "2":
        new_task = input("Enter a new task: ")

        tasks.append({
            "name": new_task,
            "completed": False
        })

        with open("Tasks.txt", "w") as file:
            json.dump(tasks, file, indent=4)

        print("Task added successfully!")

    elif choice == "3":
        print("\nYour Task List:")
        for number, task in enumerate(tasks, start=1):
            print(f"{number}. {task['name']}")

        task_number = int(input("Enter the number of the task to mark as completed: "))
        
        if 1 <= task_number <= len(tasks):
            tasks[task_number - 1]["completed"] = True

            with open("Tasks.txt", "w") as file:
                json.dump(tasks, file, indent=4)

            print("Task marked as completed!")
        else:
            print("Invalid task number.")

    elif choice == "4":
        print("Thanks for using Personal Task Tracker!")
        break

    else:
        print("Invalid choice. Please enter 1, 2, or 3, or 4.")
