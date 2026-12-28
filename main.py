print("Welcome to Personal Task Tracker!")

tasks = []

with open("Tasks.txt", "r") as file:
    for line in file:
        tasks.append(line.strip())

new_task = input("Enter a new task: ")

tasks.append(new_task)

with open("Tasks.txt", "w") as file:
    for task in tasks:
        file.write(task + "\n")

print("\nYour Task List:")
for number, task in enumerate(tasks, start=1):
    print(f"{number}. {task}")