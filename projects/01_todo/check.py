"""Test harness for the project. Run it to see how far you've got:

    python check.py

It exercises each function in todo/core.py and reports which ones pass. When
everything is green, your project is complete. (This is a hand-rolled version of
what pytest — coming in Phase 3 — will do for you automatically.)
"""

import sys

from todo import core

CHECKS = []


def check(name):
    """Register a check function under a readable name."""
    def register(fn):
        CHECKS.append((name, fn))
        return fn
    return register


@check("next_id")
def _():
    assert core.next_id([]) == 1
    seeded = [{"id": 1, "title": "a", "done": False},
              {"id": 4, "title": "b", "done": True}]
    assert core.next_id(seeded) == 5


@check("add_task")
def _():
    tasks = []
    t = core.add_task(tasks, "Buy milk")
    assert t == {"id": 1, "title": "Buy milk", "done": False}, t
    assert tasks == [t], "add_task must append the new task to the list"
    core.add_task(tasks, "Walk dog")
    assert tasks[1]["id"] == 2, "ids should increment"


@check("find_task / TaskNotFound")
def _():
    tasks = [{"id": 1, "title": "a", "done": False}]
    assert core.find_task(tasks, 1)["title"] == "a"
    try:
        core.find_task(tasks, 99)
    except core.TaskNotFound:
        pass
    else:
        raise AssertionError("find_task should raise TaskNotFound for a missing id")


@check("complete_task")
def _():
    tasks = [{"id": 1, "title": "a", "done": False}]
    core.complete_task(tasks, 1)
    assert tasks[0]["done"] is True


@check("remove_task")
def _():
    tasks = [{"id": 1, "title": "a", "done": False},
             {"id": 2, "title": "b", "done": False}]
    core.remove_task(tasks, 1)
    assert [t["id"] for t in tasks] == [2]


@check("filter_tasks")
def _():
    tasks = [{"id": 1, "title": "a", "done": True},
             {"id": 2, "title": "b", "done": False}]
    assert len(core.filter_tasks(tasks, "all")) == 2
    assert [t["id"] for t in core.filter_tasks(tasks, "done")] == [1]
    assert [t["id"] for t in core.filter_tasks(tasks, "pending")] == [2]


@check("format_task")
def _():
    assert core.format_task({"id": 3, "title": "Buy milk", "done": False}) == "[ ] 3: Buy milk"
    assert core.format_task({"id": 3, "title": "Buy milk", "done": True}) == "[x] 3: Buy milk"


@check("stats")
def _():
    tasks = [{"id": 1, "title": "a", "done": True},
             {"id": 2, "title": "b", "done": False},
             {"id": 3, "title": "c", "done": False}]
    assert core.stats(tasks) == {"total": 3, "done": 1, "pending": 2}


def main() -> int:
    passed = 0
    for name, fn in CHECKS:
        try:
            fn()
        except NotImplementedError:
            print(f"  ··  {name}  (not implemented yet)")
        except AssertionError as err:
            print(f"  ✗   {name}  ->  {err}")
        except Exception as err:  # noqa: BLE001 - report anything else too
            print(f"  ✗   {name}  ->  {type(err).__name__}: {err}")
        else:
            print(f"  ✓   {name}")
            passed += 1

    total = len(CHECKS)
    print(f"\n  {passed}/{total} checks passing")
    if passed == total:
        print("  🎉 Project complete — try it for real:  python app.py add \"Buy milk\"")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
