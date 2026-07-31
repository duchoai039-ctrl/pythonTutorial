"""Pretty-print a Sudoku board. (Provided — no need to edit.)"""


def render(board: list[list[int]]) -> str:
    """Return a human-readable grid, using '.' for empty (0) cells."""
    lines = []
    for r in range(9):
        if r % 3 == 0 and r != 0:
            lines.append("------+-------+------")
        cells = []
        for c in range(9):
            if c % 3 == 0 and c != 0:
                cells.append("|")
            cells.append(str(board[r][c]) if board[r][c] != 0 else ".")
        lines.append(" ".join(cells))
    return "\n".join(lines)
