import json, os
FILE = "tasks.json"

def load():
    if not os.path.exists(FILE):
        return []
    with open(FILE) as f:
        return json.load(f) # returns a list of tasks

def save(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=2) # save the list of tasks to the file