# Task 1: Simple To-Do List (by Shuha)

todo = []

while True:
    print("\n1.Add  2.View  3.Update  4.Delete  5.Exit")
    ch = input("Enter choice: ")

    if ch == "1":
        todo.append(input("Enter task: "))

    elif ch == "2":
        print("Tasks:", *todo, sep="\n")

    elif ch == "3":
        for i,t in enumerate(todo): print(i+1, t)
        n = int(input("Task no: "))-1
        if 0 <= n < len(todo): todo[n] = input("New task: ")

    elif ch == "4":
        for i,t in enumerate(todo): print(i+1, t)
        n = int(input("Task no: "))-1
        if 0 <= n < len(todo): todo.pop(n)

    elif ch == "5":
        break