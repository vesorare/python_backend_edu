import json
from collections.abc import Callable
from dataclasses import asdict, dataclass, field
from enum import Enum
from pathlib import Path


class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


@dataclass
class Task:
    id: int
    title: str
    done: bool = False
    priority: Priority = Priority.MEDIUM
    tags: list[str] = field(default_factory=list)
    
    def __post_init__(self) -> None:
        if not self.title.strip():
            raise ValueError
        
def filter_tasks(tasks: list[Task], predicate: Callable[[Task], bool]) -> list[Task]:
    result: list[Task] = []
    for task in tasks:
        if predicate(task):
            result.append(task)
    return result
        
    


default_file = Path("data/typed_data/tasks.json")


def save_tasks(tasks: list[Task], file_path: Path = default_file) -> None:
    tasks_data = [asdict(task) for task in tasks]
    file_path.parent.mkdir(parents=True, exist_ok=True)
    with file_path.open("w", encoding="utf-8") as f:
        json.dump(tasks_data, f, ensure_ascii=False, indent=2)


def load_tasks(file_path: Path = default_file) -> list[Task]:
    try:
        with file_path.open("r", encoding="utf-8") as f:
            loaded_tasks = json.load(f)
            return [Task(**item) for item in loaded_tasks]
    except FileNotFoundError:
        return []


def add_task(title: str, priority: Priority = Priority.MEDIUM, file_path: Path = default_file) -> Task:
    loaded_tasks = load_tasks(file_path)

    if not loaded_tasks:
        new_id = 1
    else:
        new_id = loaded_tasks[-1].id + 1

    new_task = Task(id=new_id, title=title, done=False, priority=priority)
    loaded_tasks.append(new_task)
    save_tasks(loaded_tasks, file_path)
    return new_task


def find_task(task_id: int, file_path: Path = default_file) -> Task | None:
    loaded_tasks = load_tasks(file_path)
    for task in loaded_tasks:
        if task_id == task.id:
            return task
    return None


def complete_task(task_id: int, file_path: Path = default_file) -> bool:
    loaded_tasks = load_tasks(file_path)
    for task in loaded_tasks:
        if task.id == task_id:
            task.done = True
            save_tasks(loaded_tasks, file_path)
            return True

    return False


if __name__ == "__main__":
    tasks = [
        {"id": 1, "title": "Повторить файлы", "done": False, "priority": Priority.LOW},
        {"id": 2, "title": "Изучить типизацию", "done": False, "priority": Priority.HIGH},
    ]

    dataclass_tasks = [Task(**item) for item in tasks]

    save_tasks(dataclass_tasks, default_file)
    print(load_tasks(default_file))

    add_task("Do a task", file_path=default_file)
    print(load_tasks(default_file))

    complete_task(3, file_path=default_file)
    print(load_tasks(default_file))
    
    add_task("123", file_path=default_file)
    print(load_tasks(default_file))
    
    print(find_task(1))
    print(find_task(9))
    
    filtered_tasks = filter_tasks(load_tasks(), lambda t: not t.done and t.priority == Priority.HIGH)
    print("filtered:", filtered_tasks)