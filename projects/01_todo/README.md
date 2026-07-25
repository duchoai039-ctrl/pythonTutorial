# Project 1 — A command-line to-do app

Your first real program. Instead of one-line fill-in exercises, you'll
implement a small **module** that a working CLI is already built on top of. When
your code is done, you'll have a to-do app you can actually use.

This is the Phase 1 capstone — it pulls together functions (Ch.5), lists & dicts
(Ch.6–7), comprehensions (Ch.8), exceptions (Ch.9), modules (Ch.10), type hints
(Ch.11), nested data & JSON (Ch.12), and a few idioms (Ch.13).

## What's here

```
projects/01_todo/
  README.md         you are here
  todo/
    __init__.py
    core.py         ← YOU implement this (the logic)
    storage.py      provided — JSON load/save
  app.py            provided — the command-line interface
  check.py          provided — run it to test your work
```

You only edit **`todo/core.py`**. Everything else is provided and already works
once `core.py` does.

## The data model

A task is just a dict:

```python
{"id": 1, "title": "Buy milk", "done": False}
```

The whole to-do list is a `list[dict]` of those. `storage.py` reads and writes
that list as JSON.

## Your job: implement `todo/core.py`

Each function has a docstring describing exactly what it should do. Signatures:

| Function | What it does |
| --- | --- |
| `next_id(tasks)` | the id for a new task: `1 + max id`, or `1` if empty |
| `add_task(tasks, title)` | build a task, append it, return it |
| `find_task(tasks, task_id)` | return the matching task, or raise `TaskNotFound` |
| `complete_task(tasks, task_id)` | set that task's `done` to `True` |
| `remove_task(tasks, task_id)` | remove that task from the list |
| `filter_tasks(tasks, status)` | `"all"` / `"done"` / `"pending"` |
| `format_task(task)` | `"[x] 3: Buy milk"` (done) or `"[ ] 3: Buy milk"` |
| `stats(tasks)` | `{"total": N, "done": N, "pending": N}` |

`TaskNotFound` (a custom exception) is already defined for you at the top of the
file — `complete_task` and `remove_task` should let it propagate from
`find_task`.

## The loop

Run the checker as often as you like:

```bash
python check.py
```

It prints a ✓/✗ line per function and a running score. Implement one function,
re-run, watch it turn green. (If you're using uv: `uv run python check.py`.)

When everything passes, use the real thing:

```bash
python app.py add "Buy milk"
python app.py add "Walk the dog"
python app.py list
python app.py done 1
python app.py list pending
python app.py remove 2
```

Your tasks persist to `tasks.json` in this folder between runs — open it and
you'll see the JSON from Chapter 12.

## Stretch goals (optional)

- Add a `clear` command that removes all completed tasks.
- Add a `priority` field and sort `list` output by it (Ch.13 `key=`).
- Add a `search <text>` command that lists tasks whose title contains the text.
