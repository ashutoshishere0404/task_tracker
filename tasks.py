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

# add function to only return pending tasks
def get_pending_tasks(tasks):
    pending = [task for task in tasks if not task['done']]
    list_tasks(pending)
# add function to only return completed tasks
def get_completed_tasks(tasks):
    completed = [task for task in tasks if task['done']]
    list_tasks(completed)
# deletes a task by id and saves the list
def delete_task(tasks, id):
    for task in tasks:
        if task['id'] == id:            # found = True
            tasks.remove(task)
            save(tasks)
            print(f"Task with id {id} deleted")
            return
    print(f"Task with id {id} not found")