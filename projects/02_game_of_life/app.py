"""Run the Game of Life on a glider and print each generation. (Provided.)

    python app.py            # 6 generations
    python app.py 12         # a custom number of generations

Once life/core.py is implemented, watch the glider crawl across the grid.
"""

import sys
import time

from life import core, display

WIDTH, HEIGHT = 20, 10

# A glider, placed near the top-left corner.
START = [[0] * WIDTH for _ in range(HEIGHT)]
for r, c in [(0, 1), (1, 2), (2, 0), (2, 1), (2, 2)]:
    START[r][c] = 1


def main(argv: list[str]) -> int:
    generations = int(argv[0]) if argv else 6
    grid = START
    for gen in range(generations + 1):
        print(f"generation {gen}")
        print(display.render(grid))
        print()
        if gen != generations:
            grid = core.next_generation(grid)
            time.sleep(0.15)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
