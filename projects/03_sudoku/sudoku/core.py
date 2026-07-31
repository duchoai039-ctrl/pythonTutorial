"""Sudoku validation and a backtracking solver.

A board is a 9x9 grid: list[list[int]], where 0 marks an empty cell. So
board[row][col] is one cell, board[row] is a whole row.

Implement the three functions below. This is the hard project — there is no
step-by-step. Think about the shape of the problem:

  * is_valid: three independent checks (row, column, 3x3 box). The box that
    (row, col) belongs to starts at (row // 3 * 3, col // 3 * 3).
  * find_empty: just scan for a 0.
  * solve: this is the interesting one. Backtracking — put find_empty and
    is_valid together. Try a number; if the rest solves, great; if not, undo it
    (set the cell back to 0) and try the next. If nothing fits, report failure
    so the previous choice gets undone.

Run `python check.py` as you go, and `python app.py` once it works.
"""


def is_valid(board: list[list[int]], row: int, col: int, num: int) -> bool:
    """Can `num` (1-9) be placed at (row, col) without breaking Sudoku rules?
    num must not already appear in that row, that column, or that 3x3 box.
    Assume the target cell is currently empty."""
    # TODO
    raise NotImplementedError


def find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    """Return (row, col) of the first empty cell (0), scanning row by row, or
    None if the board is completely filled."""
    # TODO
    raise NotImplementedError


def solve(board: list[list[int]]) -> bool:
    """Fill the board in place using backtracking. Return True if it gets solved,
    or False if the puzzle has no solution."""
    # TODO
    raise NotImplementedError
