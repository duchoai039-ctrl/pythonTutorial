"""JSON persistence for the to-do list. (Provided — you don't need to edit this.)

This is here so you can see a real example of the json + file-handling ideas
from Chapters 9 and 12 working together.
"""

import json
from pathlib import Path


def load(path: str) -> list[dict]:
    """Load tasks from a JSON file. Returns [] if the file doesn't exist yet."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    return json.loads(text)


def save(path: str, tasks: list[dict]) -> None:
    """Write tasks to a JSON file, pretty-printed."""
    Path(path).write_text(json.dumps(tasks, indent=2), encoding="utf-8")
