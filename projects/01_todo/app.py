"""Command-line interface for the to-do app. (Provided — no need to edit.)

Once you've implemented todo/core.py, this actually works:

    python app.py add "Buy milk"
    python app.py add "Walk the dog"
    python app.py list
    python app.py done 1
    python app.py list pending
    python app.py remove 2

Tasks are saved to tasks.json in this folder between runs.
"""

import sys

from todo import core, storage

DB = "tasks.json"


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 0

    command, *rest = argv
    tasks = storage.load(DB)

    try:
        if command == "add":
            task = core.add_task(tasks, " ".join(rest))
            print(f"added {core.format_task(task)}")
        elif command == "list":
            status = rest[0] if rest else "all"
            for task in core.filter_tasks(tasks, status):
                print(core.format_task(task))
            s = core.stats(tasks)
            print(f"-- {s['pending']} pending, {s['done']} done")
        elif command == "done":
            core.complete_task(tasks, int(rest[0]))
            print("marked done")
        elif command == "remove":
            core.remove_task(tasks, int(rest[0]))
            print("removed")
        else:
            print(f"unknown command: {command}")
            print(__doc__)
            return 2
    except core.TaskNotFound as err:
        print(f"error: {err}")
        return 1

    storage.save(DB, tasks)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
