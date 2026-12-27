from storage import load, save
from tasks import add_task, list_tasks, mark_done

def main():
    tasks = load()
    print("Welcome to the todo tracker")
    while True:
        print("Press 1 to add a new task")
        print("Press 2 to list all tasks")
        print("Press 3 to mark a task as done")
        print("Press 4 to exit")
        choice = input("Enter your choice: ")
        if choice == 1:
            add_task(tasks, input("Enter the task title: "))
        elif choice == 2:
            list_tasks(tasks)
        elif choice == 3:
            mark_done(tasks, input("Enter the task id: "))
        elif choice == 4:
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()