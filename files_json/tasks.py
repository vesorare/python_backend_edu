import json
from pathlib import Path

default_file = Path("data/tasks.json")


tasks = [
    {"id": 1, "title": "Повторить файлы", "done": False},
    {"id": 2, "title": "Изучить типизацию", "done": False},
]


def save_tasks(tasks, file_path=default_file):
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(tasks, f, ensure_ascii=False, indent=2)


def load_tasks(file_path=default_file):
    try:
        with file_path.open("r", encoding="utf-8") as f:
            loaded_tasks = json.load(f)
            return loaded_tasks
    except FileNotFoundError:
        return []


def add_task(title, file_path=default_file):
    loaded_tasks = load_tasks(file_path)

    if not loaded_tasks:
        new_id = 1
    else:
        new_id = loaded_tasks[-1]["id"] + 1

    new_task = {"id": new_id, "title": title, "done": False}
    loaded_tasks.append(new_task)
    save_tasks(loaded_tasks, file_path)
    return new_task


def complete_task(task_id, file_path=default_file):
    loaded_tasks = load_tasks(file_path)
    for task in loaded_tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(loaded_tasks, file_path)
            return True

    return False


if __name__ == "__main__":
    save_tasks(tasks, default_file)
    print(load_tasks(default_file))

    add_task("Do a task", file_path=default_file)
    print(load_tasks(default_file))

    complete_task(3, file_path=default_file)

    print(load_tasks(default_file))
