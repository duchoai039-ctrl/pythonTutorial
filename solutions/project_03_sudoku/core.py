# Reference solution for the Phase 1 project 03 (projects/03_sudoku/sudoku/core.py).
"""Sudoku validation and a backtracking solver.

A board is a 9x9 grid: list[list[int]], where 0 marks an empty cell.
"""


def is_valid(board: list[list[int]], row: int, col: int, num: int) -> bool:
    """Can `num` (1-9) be placed at (row, col) without breaking Sudoku rules?

    Checks that num does not already appear in that row, that column, or that
    3x3 box. Assumes the target cell is currently empty.
    """
    if num in board[row]:
        return False
    if any(board[r][col] == num for r in range(9)):
        return False
    box_row, box_col = 3 * (row // 3), 3 * (col // 3)
    for r in range(box_row, box_row + 3):
        for c in range(box_col, box_col + 3):
            if board[r][c] == num:
                return False
    return True


def find_empty(board: list[list[int]]) -> tuple[int, int] | None:
    """Return (row, col) of the first empty cell (scanning row by row), or None
    if the board is completely filled."""
    for r in range(9):
        for c in range(9):
            if board[r][c] == 0:
                return (r, c)
    return None


def solve(board: list[list[int]]) -> bool:
    """Fill the board in place using backtracking. Return True if solved, False
    if the puzzle has no solution."""
    spot = find_empty(board)
    if spot is None:
        return True
    row, col = spot
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            board[row][col] = num
            if solve(board):
                return True
            board[row][col] = 0  # backtrack
    return False
