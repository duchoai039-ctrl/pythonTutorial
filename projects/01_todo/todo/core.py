"""Core to-do logic: pure functions over a list of task dicts.

A task is a dict:  {"id": int, "title": str, "done": bool}
The whole list is a list[dict] of those.

Implement each function below (replace the `raise NotImplementedError`). Run
`python check.py` to test your work, and `python app.py ...` to use the app for
real. `TaskNotFound` is provided for you.
"""


class TaskNotFound(Exception):
    """Raised when no task has the requested id."""


def next_id(tasks: list[dict]) -> int:
    """Return the id for a new task: 1 + the current max id, or 1 if empty."""
    # TODO: implement me
    raise NotImplementedError


def add_task(tasks: list[dict], title: str) -> dict:
    """Build {"id": next_id(tasks), "title": title, "done": False}, append it to
    tasks, and return it."""
    # TODO
    raise NotImplementedError


def find_task(tasks: list[dict], task_id: int) -> dict:
    """Return the task whose "id" equals task_id, or raise TaskNotFound."""
    # TODO
    raise NotImplementedError


def complete_task(tasks: list[dict], task_id: int) -> None:
    """Set the matching task's "done" to True. Let TaskNotFound propagate if the
    id doesn't exist (find_task already raises it)."""
    # TODO
    raise NotImplementedError


def remove_task(tasks: list[dict], task_id: int) -> None:
    """Remove the matching task from tasks. TaskNotFound if the id is missing."""
    # TODO
    raise NotImplementedError


def filter_tasks(tasks: list[dict], status: str) -> list[dict]:
    """Return tasks matching status: "all", "done", or "pending"."""
    # TODO
    raise NotImplementedError


def format_task(task: dict) -> str:
    """Render as '[x] 3: Buy milk' when done, '[ ] 3: Buy milk' when not."""
    # TODO
    raise NotImplementedError


def stats(tasks: list[dict]) -> dict[str, int]:
    """Return {"total": N, "done": N, "pending": N}."""
    # TODO
    raise NotImplementedError
