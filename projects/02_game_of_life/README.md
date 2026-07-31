# Project 2 — Conway's Game of Life  🦠  (medium)

A cellular automaton: a grid of cells that live and die by four tiny rules, yet
produce startlingly complex patterns — blinkers, gliders, whole "guns." You'll
implement the engine, then watch a glider crawl across the screen.

The thinking here is a real trap that Chapter 6 warned you about: you must build
**each new generation from the old one all at once**. If you edit the grid in
place, later cells see their neighbours' *new* states and everything breaks. So
`next_generation` has to return a brand-new grid.

## What's here

```
projects/02_game_of_life/
  README.md
  life/
    __init__.py
    core.py       ← YOU implement this
    display.py    provided — renders a grid with # and .
  app.py          provided — animates a glider
  check.py        provided — run it to test your work
```

You edit only **`life/core.py`**.

## The grid

A grid is a `list[list[int]]` of `1` (alive) and `0` (dead):

```python
grid[row][col]        # one cell
len(grid), len(grid[0])   # height, width
```

## The rules (Conway)

For every cell, count its live neighbours (the 8 surrounding cells):

- A **live** cell with **2 or 3** live neighbours stays alive; otherwise it dies
  (loneliness or overcrowding).
- A **dead** cell with **exactly 3** live neighbours becomes alive (birth).

## Your job: implement `life/core.py`

| Function | What it does |
| --- | --- |
| `count_live_neighbors(grid, row, col)` | how many of the 8 neighbours are alive? Cells off the edge count as dead. |
| `will_live(alive, neighbors)` | apply the rules above → `True`/`False` |
| `next_generation(grid)` | return a **new** grid one step forward |

Build them in that order — `next_generation` just combines the first two over
every cell. Watch out for the grid edges in `count_live_neighbors` (don't index
outside the grid), and remember: **`next_generation` must not modify its input.**

## The loop

```bash
python check.py     # or: uv run python check.py
```

The checker uses the two classic small patterns — a **block** (never changes)
and a **blinker** (flips every step) — plus a test that you didn't mutate the
input. When it's green:

```bash
python app.py       # animate a glider
python app.py 12    # for 12 generations
```

## Stretch goals (optional)

- Make the grid **wrap around** at the edges (a toroidal world), so a glider
  reappears on the far side. (Hint: `% width`, `% height`.)
- Load a starting pattern from a text file of `#`/`.` lines.
- Add other patterns (a "toad", a "beacon", a glider gun) to `app.py`.
