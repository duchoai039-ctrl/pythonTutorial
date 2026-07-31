# Project 3 — Sudoku solver  🧩  (hard)

The hard one for Phase 1. You'll write a program that **solves any Sudoku
puzzle** — which means implementing the classic *backtracking* algorithm. It's
not much code, but it demands real algorithmic thinking: recursion, undoing
choices, and searching a space of possibilities. When it clicks, you'll have
written something genuinely clever.

No new syntax here — this is entirely about *problem-solving* with the Python
you already know.

## What's here

```
projects/03_sudoku/
  README.md
  sudoku/
    __init__.py
    core.py       ← YOU implement this (is_valid, find_empty, solve)
    display.py    provided — pretty-prints a board
  app.py          provided — solves the sample puzzle and prints it
  check.py        provided — run it to test your work
```

You edit only **`sudoku/core.py`**.

## The board

A board is a 9x9 grid — a `list[list[int]]` — where `0` means an empty cell:

```python
board[row][col]   # one cell
board[row]        # a whole row (a list of 9 ints)
```

## Your job: implement `sudoku/core.py`

Three functions, each described by its docstring:

| Function | What it does |
| --- | --- |
| `is_valid(board, row, col, num)` | can `num` go at `(row, col)` without repeating in the row, column, or 3x3 box? |
| `find_empty(board)` | `(row, col)` of the first `0`, or `None` if the board is full |
| `solve(board)` | fill the board **in place** by backtracking; return `True`/`False` |

### The idea behind `solve` (backtracking)

1. Find an empty cell. If there are none, the board is solved — return `True`.
2. Try each number `1..9` that `is_valid` there.
3. Place it, then **recurse** to solve the rest. If that succeeds, return `True`.
4. If it didn't, **undo** your guess (set the cell back to `0`) and try the next
   number.
5. If no number works, return `False` — this backs out to the previous cell so
   *its* guess gets undone too.

That "place → recurse → undo" loop is backtracking. It's worth drawing on paper.

## The loop

```bash
python check.py     # or: uv run python check.py
```

`is_valid` and `find_empty` are testable on their own, so implement those first
and watch them go green — then `solve` builds on them. When everything passes:

```bash
python app.py       # prints the sample puzzle and its solution
```

## Stretch goals (optional)

- Print how many cells were empty (how much work the solver did).
- Detect puzzles with **no** solution and report it (the checker already tries
  one — `app.py` will say "No solution found").
- Add a `count_solutions(board)` that finds how many solutions a puzzle has (a
  proper Sudoku has exactly one). Hint: don't stop at the first — keep going.
- Generate a puzzle by solving an empty board (shuffle the numbers tried) and
  removing cells.
