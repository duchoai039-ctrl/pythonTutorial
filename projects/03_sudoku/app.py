"""Solve a Sudoku puzzle and print it. (Provided — no need to edit.)

    python app.py

Once sudoku/core.py is implemented, this prints the puzzle and its solution.
"""

import copy
import sys

from sudoku import core, display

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


def main() -> int:
    board = copy.deepcopy(PUZZLE)
    print("Puzzle:")
    print(display.render(board))
    if core.solve(board):
        print("\nSolved:")
        print(display.render(board))
        return 0
    print("\nNo solution found.")
    return 1


if __name__ == "__main__":
    sys.exit(main())
