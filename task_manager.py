tasks = []


def add_task(task):
    if not task.strip():
        raise ValueError("Task must not be empty")
    tasks.append({"title": task, "completed": False})
    return tasks


def complete_task(index):
    if index < 0:
        raise IndexError("Task index must not be negative")
    tasks[index]["completed"] = True


def delete_task(index):
    if index < 0:
        raise IndexError("Task index must not be negative")
    del tasks[index]


def get_tasks():
    return tasks
