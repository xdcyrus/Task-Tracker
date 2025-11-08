import json 
import os 

TASKS_FILE="taskdb.json"

def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, 'r') as f:
        return json.load(f)


def save_tasks(tasks):
    with open(TASKS_FILE, 'w') as f:
        json.dump(tasks, f, indent=2)



def add_task(description):
    tasks = load_tasks()
    task_id = max([t['id'] for t in tasks], default=0) + 1
    tasks.append({'id': task_id, 'description': description, 'status': 'todo'})
    save_tasks(tasks)
    print(f"Task added (ID: {task_id})")

def update_task(task_id, description):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['description'] = description
            save_tasks(tasks)
            print(f"Task {task_id} updated")
            return
    print(f"Task {task_id} not found")

def delete_task(task_id):
    tasks = load_tasks()
    save_tasks([t for t in tasks if t['id'] != task_id])
    print(f"Task {task_id} deleted")

def mark_task(task_id, status):
    tasks = load_tasks()
    for task in tasks:
        if task['id'] == task_id:
            task['status'] = status
            save_tasks(tasks)
            print(f"Task {task_id} marked as {status}")
            return
    print(f"Task {task_id} not found")

def list_tasks(status=None):
    tasks = load_tasks()
    if status:
        tasks = [t for t in tasks if t['status'] == status]
    
    if not tasks:
        print("No tasks found")
        return
    
    for task in tasks:
        print(f"[{task['id']}] {task['description']} - {task['status']}")

if __name__ == '__main__':
    import sys
    
    if len(sys.argv) < 2:
        print("Usage: python task_tracker.py <command> [args]")
        print("  add <description>")
        print("  update <id> <description>")
        print("  delete <id>")
        print("  mark <id> <status>  (todo/in-progress/done)")
        print("  list [status]")
        exit()
    
    cmd = sys.argv[1]
    
    if cmd == 'add' and len(sys.argv) > 2:
        add_task(' '.join(sys.argv[2:]))
    elif cmd == 'update' and len(sys.argv) > 3:
        update_task(int(sys.argv[2]), ' '.join(sys.argv[3:]))
    elif cmd == 'delete' and len(sys.argv) > 2:
        delete_task(int(sys.argv[2]))
    elif cmd == 'mark' and len(sys.argv) > 3:
        mark_task(int(sys.argv[2]), sys.argv[3])
    elif cmd == 'list':
        list_tasks(sys.argv[2] if len(sys.argv) > 2 else None)
    else:
        print("Invalid command or missing arguments")
