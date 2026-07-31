"""Conway's Game of Life.

A grid is a list[list[int]] of 1 (alive) and 0 (dead). So grid[row][col] is one
cell; len(grid) is the height and len(grid[0]) is the width.

Implement the three functions below. Build them in order — next_generation just
applies the first two to every cell. Two things to watch:

  * In count_live_neighbors, don't index off the edge of the grid. Cells outside
    the grid are dead. Checking 0 <= r < height and 0 <= c < width first is the
    usual way.
  * next_generation must return a NEW grid. If you edit the grid in place, later
    cells will see their neighbours' updated states and the whole simulation
    breaks. (This is the reference-vs-copy idea from Chapter 6, for real.)

Run `python check.py` as you go, and `python app.py` once it works.
"""


def count_live_neighbors(grid: list[list[int]], row: int, col: int) -> int:
    """Count the live cells among the up-to-8 neighbours of (row, col). Cells off
    the edge of the grid count as dead."""
    # TODO
    raise NotImplementedError


def will_live(alive: bool, neighbors: int) -> bool:
    """Conway's rules: a live cell survives with 2 or 3 live neighbours; a dead
    cell becomes alive with exactly 3; otherwise the cell is dead next turn."""
    # TODO
    raise NotImplementedError


def next_generation(grid: list[list[int]]) -> list[list[int]]:
    """Return a NEW grid one generation forward, without modifying the input."""
    # TODO
    raise NotImplementedError
