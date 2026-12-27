from storage import load, save
from tasks import add_task, list_tasks, mark_done, get_pending_tasks, get_completed_tasks, delete_task

def main():
    tasks = load()
    print("Welcome to the todo tracker")
    while True:
        print("Press 1 to add a new task")
        print("Press 2 to list all tasks")
        print("Press 3 to mark a task as done")
        print("Press 4 to list pending tasks")
        print("Press 5 to list completed tasks")
        print("Press 6 to delete a task")
        print("Press 7 to exit")
        choice = int(input("Enter your choice: "))
        if choice == 1:
            add_task(tasks, input("Enter the task title: ")) # 2nd para is
        elif choice == 2: # no input needed
            list_tasks(tasks)
        elif choice == 3: # 2nd para is int
            mark_done(tasks, int(input("Enter the task id: ")))
        elif choice == 4:
            get_pending_tasks(tasks)
        elif choice == 5:
            get_completed_tasks(tasks)
        elif choice == 6:
            delete_task(tasks, int(input("Enter the task id: ")))
        elif choice == 7:
            break
        else:
            print("Invalid choice")

if __name__ == "__main__":
    main()