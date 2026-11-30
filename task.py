tasks = [
    {"id": 1, "title": "Learn Git", "status": "done"},
    {"id": 2, "title": "Learn GitHub", "status": "todo"},
    {"id": 3, "title": "Practice Pull Requests", "status": "todo"},
]


def get_tasks():
    return tasks


def get_tasks_by_status(status):
    return [task for task in tasks if task["status"] == status]

def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = "done"
            return True

    return False
