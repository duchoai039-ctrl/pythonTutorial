# Reference solution for the Phase 1 project (projects/01_todo/todo/core.py).
"""Core to-do logic: pure functions over a list of task dicts."""


class TaskNotFound(Exception):
    """Raised when no task has the requested id."""


def next_id(tasks: list[dict]) -> int:
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def add_task(tasks: list[dict], title: str) -> dict:
    task = {"id": next_id(tasks), "title": title, "done": False}
    tasks.append(task)
    return task


def find_task(tasks: list[dict], task_id: int) -> dict:
    for task in tasks:
        if task["id"] == task_id:
            return task
    raise TaskNotFound(f"no task with id {task_id}")


def complete_task(tasks: list[dict], task_id: int) -> None:
    find_task(tasks, task_id)["done"] = True


def remove_task(tasks: list[dict], task_id: int) -> None:
    tasks.remove(find_task(tasks, task_id))


def filter_tasks(tasks: list[dict], status: str) -> list[dict]:
    if status == "all":
        return list(tasks)
    if status == "done":
        return [t for t in tasks if t["done"]]
    if status == "pending":
        return [t for t in tasks if not t["done"]]
    raise ValueError(f"unknown status: {status!r}")


def format_task(task: dict) -> str:
    box = "x" if task["done"] else " "
    return f"[{box}] {task['id']}: {task['title']}"


def stats(tasks: list[dict]) -> dict[str, int]:
    done = sum(1 for t in tasks if t["done"])
    return {"total": len(tasks), "done": done, "pending": len(tasks) - done}
