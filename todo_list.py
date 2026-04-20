tasks = []

while True:
    print("\n--- TO DO LIST ---")
    print("1 - Add task")
    print("2 - Show tasks")
    print("3 - Remove task")
    print("4 - Exit")

    option = input("Choose an option: ")

    if option == "1":
        task = input("Type a task: ")
        tasks.append(task)
        print("Task successfully added!")

    elif option == "2":
        print("\nTasks:")

        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            for i, t in enumerate(tasks, start=1):
                print(i, "-", t)

    elif option == "3":
        print("\nTasks:")

        if len(tasks) == 0:
            print("No tasks yet.")
        else:
            for i, t in enumerate(tasks, start=1):
                print(i, "-", t)

            index = int(input("Enter task number to remove: ")) - 1

            if 0 <= index < len(tasks):
                removed = tasks.pop(index)
                print("Task removed successfully:", removed)
            else:
                print("Invalid number")

    elif option == "4":
        print("Goodbye!")
        break

    else:
        print("Invalid option")
    