"""Render a Game of Life grid as text. (Provided — no need to edit.)"""


def render(grid: list[list[int]]) -> str:
    """Return the grid as text: '#' for a live cell, '.' for a dead one."""
    return "\n".join("".join("#" if cell else "." for cell in row) for row in grid)
