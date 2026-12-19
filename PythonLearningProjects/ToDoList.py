#TODOLIST:
import json 

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    
def save_tasks():
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

tasks = load_tasks()

while True:
    print("\n1. Add task")
    print("2. View task")
    print("3. Delete task")
    print("4. Quit")
    
    choice = input("Choice: ")

    if choice == "1":
        new_task = input("Enter task: ")
        tasks.append(new_task)
        save_tasks()
        print("Task added!")
    elif choice == "2":
        number = 1
        for task in tasks:            
            print(f"{number}. {task}")
            number += 1     
        if len(tasks) == 0:
            print("No tasks yet!")          
    elif choice == "3":
        try:
            num = int(input("Enter task number: "))
        except ValueError:
            print("Invalid numbers only!")
            continue
        if num < 1 or num > len(tasks):
            print("Task don't exist!")
            continue
        tasks.pop(num - 1)
        save_tasks()
        print(f"Task {num} have been deleted!")
    elif choice == "4":
        break
    else:
        print("Invalid choice!") 