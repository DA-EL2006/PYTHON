#------------------------------------
# AUTHOR: KAYODE DAVID ODUNAYO
#------------------------------------

tasks = []
print("-----------------------------------------")
print("Welcome to your terminal to-do-lists app")
print("-----------------------------------------")

while True:
    tasks_input = input("Input your task here: ")
    option = input("Save/End: ")
    
    if option == "Save":
        tasks.append(tasks_input)
        continue
    elif option == "End":
        tasks.append(tasks_input)
        print("-----------------------------------------")
        print(f"Here is a list of all your tasks;")
        print("-----------------------------------------")
        for task in tasks:
            print(task)
        break
    else:
        print("Invalid option used")
        break