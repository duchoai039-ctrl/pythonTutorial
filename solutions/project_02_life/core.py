# Reference solution for Phase 1 project 02 (projects/02_game_of_life/life/core.py).
"""Conway's Game of Life.

A grid is a list[list[int]] of 1 (alive) and 0 (dead). Every generation, all
cells update at once based on their eight neighbours.
"""


def count_live_neighbors(grid: list[list[int]], row: int, col: int) -> int:
    """Count the live cells among the up-to-8 neighbours of (row, col). Cells
    off the edge of the grid count as dead."""
    rows, cols = len(grid), len(grid[0])
    total = 0
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            if dr == 0 and dc == 0:
                continue
            r, c = row + dr, col + dc
            if 0 <= r < rows and 0 <= c < cols:
                total += grid[r][c]
    return total


def will_live(alive: bool, neighbors: int) -> bool:
    """Apply Conway's rules: a live cell survives with 2 or 3 neighbours; a dead
    cell becomes alive with exactly 3; everything else is dead next turn."""
    if alive:
        return neighbors in (2, 3)
    return neighbors == 3


def next_generation(grid: list[list[int]]) -> list[list[int]]:
    """Return a NEW grid for the next generation. The input grid is not
    modified — every cell is decided from the current grid at once."""
    rows, cols = len(grid), len(grid[0])
    return [
        [1 if will_live(bool(grid[r][c]), count_live_neighbors(grid, r, c)) else 0
         for c in range(cols)]
        for r in range(rows)
    ]
