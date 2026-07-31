"""Test harness for the Sudoku project. Run it to see how far you've got:

    python check.py

It exercises is_valid, find_empty, and solve in sudoku/core.py. The solve test
doesn't compare against a memorised grid — it checks that the result really is a
valid, complete Sudoku (every row, column, and box holds 1-9) and that your
solver kept all the original clues. When it's all green, you're done.
"""

import copy
import sys

from sudoku import core

# The classic example puzzle (0 = empty). It has a single unique solution.
PUZZLE = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 6, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 0, 0, 0, 6],
    [0, 6, 0, 0, 0, 0, 2, 8, 0],
    [0, 0, 0, 4, 1, 9, 0, 0, 5],
    [0, 0, 0, 0, 8, 0, 0, 7, 9],
]

CHECKS = []


def check(name):
    def register(fn):
        CHECKS.append((name, fn))
        return fn
    return register


@check("is_valid")
def _():
    assert core.is_valid(PUZZLE, 0, 2, 5) is False, "5 is already in row 0"
    assert core.is_valid(PUZZLE, 0, 2, 6) is False, "6 is already in the top-left box"
    assert core.is_valid(PUZZLE, 0, 2, 4) is True, "4 breaks no rule at (0, 2)"


@check("find_empty")
def _():
    assert core.find_empty(PUZZLE) == (0, 2), "first empty cell, scanning by row"
    full = [[1] * 9 for _ in range(9)]
    assert core.find_empty(full) is None, "a full board has no empty cell"


@check("solve")
def _():
    board = copy.deepcopy(PUZZLE)
    assert core.solve(board) is True, "this puzzle is solvable"
    assert all(0 not in row for row in board), "no cell should still be empty"

    for r in range(9):
        for c in range(9):
            if PUZZLE[r][c] != 0:
                assert board[r][c] == PUZZLE[r][c], "original clues must be preserved"

    full = list(range(1, 10))
    for r in range(9):
        assert sorted(board[r]) == full, f"row {r} must contain 1-9"
    for c in range(9):
        assert sorted(board[r][c] for r in range(9)) == full, f"column {c} must contain 1-9"
    for box_row in range(0, 9, 3):
        for box_col in range(0, 9, 3):
            box = [board[r][c] for r in range(box_row, box_row + 3) for c in range(box_col, box_col + 3)]
            assert sorted(box) == full, "each 3x3 box must contain 1-9"


@check("solve reports an unsolvable board")
def _():
    board = [[0] * 9 for _ in range(9)]
    board[0] = [1, 2, 3, 4, 5, 6, 7, 8, 0]  # only 9 can finish row 0...
    board[1][8] = 9                          # ...but a 9 already sits in that column
    assert core.solve(board) is False, "no value fits the last cell of row 0"


def main() -> int:
    passed = 0
    for name, fn in CHECKS:
        try:
            fn()
        except NotImplementedError:
            print(f"  ··  {name}  (not implemented yet)")
        except AssertionError as err:
            print(f"  ✗   {name}  ->  {err}")
        except Exception as err:  # noqa: BLE001
            print(f"  ✗   {name}  ->  {type(err).__name__}: {err}")
        else:
            print(f"  ✓   {name}")
            passed += 1

    total = len(CHECKS)
    print(f"\n  {passed}/{total} checks passing")
    if passed == total:
        print("  🎉 Solver complete — watch it run:  python app.py")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
