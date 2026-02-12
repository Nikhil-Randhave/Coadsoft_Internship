task_box = []


def insert_new_task():
    work = input("Type your task: ")
    task_box.append(work)
    print("New task stored successfully!\n")


def display_all_tasks():
    if len(task_box) == 0:
        print("Task list is empty!\n")
    else:
        print("\n---- Your Tasks ----")
        index = 1
        for item in task_box:
            print(str(index) + " -> " + item)
            index += 1
        print()


def remove_task():
    display_all_tasks()
    if len(task_box) > 0:
        pos = int(input("Enter task number to remove: "))
        if pos >= 1 and pos <= len(task_box):
            deleted = task_box.pop(pos - 1)
            print("Removed:", deleted)
        else:
            print("Wrong position entered!\n")


while True:
    print("A. Add Task")
    print("B. Show Tasks")
    print("C. Delete Task")
    print("D. Quit")

    opt = input("Select option: ").upper()

    if opt == "A":
        insert_new_task()
    elif opt == "B":
        display_all_tasks()
    elif opt == "C":
        remove_task()
    elif opt == "D":
        print("Program closed.")
        break
    else:
        print("Please choose valid option!\n")
