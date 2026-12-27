#add_task(tasks, title), list_tasks(tasks), mark_done(tasks, id)
from storage import save
def add_task(tasks, title):
    # create task and put into tasks list
    task = {'id': len(tasks)+1, 'title':title, 'done':False}
    tasks.append(task)
    save(tasks)
def list_tasks(tasks):
    # print all tasks
    for task in tasks:
        print(f"{task['id']}, {task['title']}, {task['done']}")
    pass
def mark_done(tasks, id):
    # mark a task as done
    found = False
    for task in tasks:
        if task['id'] == id:
            found = True
            task['done'] = True
            break
    if not found:
        print(f"Task with id {id} not found")
        return
    save(tasks)
    print(f"Task with id {id} marked as done")