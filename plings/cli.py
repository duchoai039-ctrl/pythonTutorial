"""Pythonlings command-line interface: watch, run, hint, list."""

from __future__ import annotations

import sys
import time

from . import ui
from .core import (
    ROOT,
    Exercise,
    Result,
    find_by_name,
    has_marker,
    load_exercises,
    run_exercise,
)

POLL_SECONDS = 0.4


def _rel(ex: Exercise) -> str:
    return str(ex.path.relative_to(ROOT))


def _mtime(ex: Exercise) -> float:
    try:
        return ex.path.stat().st_mtime
    except OSError:
        return 0.0


def _print_failure_body(ex: Exercise, result: Result, marker: bool) -> None:
    if marker:
        print(ui.yellow("  ⚠  This exercise still has the  # I AM NOT DONE  marker."))
        if result.ok:
            print("     Your code already passes — delete that line and save to continue.")
        else:
            print("     Read it, solve the TASK, then delete that line and save.")
    if not result.ok:
        print(ui.red("  ✗ Not passing yet. Python said:"))
        print()
        err = (result.stderr or result.stdout or "(no output)").strip()
        print(ui.dim(ui.indent(err)))
    print()
    print(ui.dim("  💡 stuck? run:  ") + f"plings hint {ex.name}")


def _print_current(
    ex: Exercise,
    exercises: list[Exercise],
    result: Result,
    marker: bool,
    done_count: int,
) -> None:
    total = len(exercises)
    print(
        ui.bold("Pythonlings")
        + "   "
        + ui.dim(f"{done_count}/{total}")
        + "  "
        + ui.progress_bar(done_count, total)
    )
    print()
    print(ui.cyan("▶ " + ex.name) + "   " + ui.dim(_rel(ex)))
    print()
    _print_failure_body(ex, result, marker)
    print()
    print(ui.dim("  Edit the file and save — I'll re-check automatically.  Ctrl-C to stop."))


def _print_all_done(total: int) -> None:
    print(ui.green(ui.bold("  🎉 All exercises complete!")))
    print()
    print(f"  You finished all {total} exercises. Nice work.")
    print()
    print("  Next up: the capstone project — build a real command-line to-do app.")
    print(ui.dim("  See projects/01_todo/README.md, then run `python check.py` in that folder."))


def cmd_watch(exercises: list[Exercise]) -> int:
    done: set[str] = set()
    prev_pending: str | None = None
    try:
        while True:
            pending: Exercise | None = None
            pending_result = Result(ok=False, stdout="", stderr="")
            pending_marker = False
            for ex in exercises:
                if ex.name in done:
                    continue
                marker = has_marker(ex)
                result = run_exercise(ex)
                if not marker and result.ok:
                    done.add(ex.name)
                    continue
                pending, pending_result, pending_marker = ex, result, marker
                break

            ui.clear()
            if pending is None:
                _print_all_done(len(exercises))
                return 0

            if prev_pending is not None and prev_pending != pending.name and prev_pending in done:
                print(ui.green(f"  ✓ {prev_pending} solved!"))
                print()

            _print_current(pending, exercises, pending_result, pending_marker, len(done))
            prev_pending = pending.name

            mtime = _mtime(pending)
            while _mtime(pending) == mtime:
                time.sleep(POLL_SECONDS)
    except KeyboardInterrupt:
        print()
        print(ui.dim("Stopped. Your progress lives in the exercise files — run `plings watch` to resume."))
        return 0


def cmd_run(exercises: list[Exercise], name: str) -> int:
    ex = find_by_name(exercises, name)
    if ex is None:
        print(ui.red(f"No exercise named {name!r}. Try `plings list`."))
        return 2
    marker = has_marker(ex)
    result = run_exercise(ex)
    print(ui.cyan("▶ " + ex.name) + "   " + ui.dim(_rel(ex)))
    print()
    if result.stdout.strip():
        print(ui.dim(ui.indent(result.stdout.strip())))
        print()
    if result.ok and not marker:
        print(ui.green("  ✓ Passing!"))
        return 0
    _print_failure_body(ex, result, marker)
    return 1


def cmd_hint(exercises: list[Exercise], name: str) -> int:
    ex = find_by_name(exercises, name)
    if ex is None:
        print(ui.red(f"No exercise named {name!r}. Try `plings list`."))
        return 2
    print(ui.yellow(f"💡 hint for {ex.name}:"))
    print()
    print(ui.indent(ex.hint or "(no hint for this one — you've got it!)"))
    return 0


def cmd_list(exercises: list[Exercise]) -> int:
    done = 0
    for ex in exercises:
        marker = has_marker(ex)
        ok = run_exercise(ex).ok and not marker
        if ok:
            done += 1
            status = ui.green("✓ done   ")
        elif marker:
            status = ui.yellow("⚠ todo   ")
        else:
            status = ui.red("✗ failing")
        print(f"  {status}  {ex.name:<14} {ui.dim(ex.dir)}")
    print()
    print("  " + ui.progress_bar(done, len(exercises)) + f"  {done}/{len(exercises)}")
    return 0


def print_help() -> None:
    print(ui.bold("Pythonlings") + " — a Rustlings-style path through Python\n")
    print("Usage:")
    print("  plings watch           " + ui.dim("start the interactive watcher (start here!)"))
    print("  plings run <name>      " + ui.dim("run one exercise once"))
    print("  plings hint <name>     " + ui.dim("show the hint for an exercise"))
    print("  plings list            " + ui.dim("show every exercise and its status"))
    print()
    print(ui.dim("New here? Read book/00-setup.md, then run `plings watch`."))


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    exercises = load_exercises()
    if not argv:
        print_help()
        return 0

    cmd, *rest = argv
    if cmd in ("watch", "w"):
        return cmd_watch(exercises)
    if cmd in ("run", "r"):
        if not rest:
            print(ui.red("usage: plings run <name>"))
            return 2
        return cmd_run(exercises, rest[0])
    if cmd in ("hint", "h"):
        if not rest:
            print(ui.red("usage: plings hint <name>"))
            return 2
        return cmd_hint(exercises, rest[0])
    if cmd in ("list", "ls", "l"):
        return cmd_list(exercises)
    if cmd in ("-h", "--help", "help"):
        print_help()
        return 0

    print(ui.red(f"unknown command: {cmd}"))
    print()
    print_help()
    return 2
