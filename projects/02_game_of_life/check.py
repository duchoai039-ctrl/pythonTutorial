"""Test harness for the Game of Life project. Run it to check your work:

    python check.py

It tests each function in life/core.py, including the two famous small patterns:
a block (which never changes) and a blinker (which flips every generation).
"""

import copy
import sys

from life import core

# A 2x2 block: a "still life" that never changes.
BLOCK = [
    [1, 1, 0, 0],
    [1, 1, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
]

# A blinker: three in a column becomes three in a row, and back again.
BLINKER_V = [
    [0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0],
]
BLINKER_H = [
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
    [0, 1, 1, 1, 0],
    [0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0],
]

CHECKS = []


def check(name):
    def register(fn):
        CHECKS.append((name, fn))
        return fn
    return register


@check("count_live_neighbors")
def _():
    assert core.count_live_neighbors(BLOCK, 0, 0) == 3, "corner of the block"
    assert core.count_live_neighbors(BLOCK, 0, 2) == 2, "just outside the block"
    assert core.count_live_neighbors(BLOCK, 3, 3) == 0, "far corner, no neighbours"


@check("will_live (Conway's rules)")
def _():
    assert core.will_live(True, 1) is False, "live cell, underpopulation"
    assert core.will_live(True, 2) is True, "live cell survives on 2"
    assert core.will_live(True, 3) is True, "live cell survives on 3"
    assert core.will_live(True, 4) is False, "live cell, overpopulation"
    assert core.will_live(False, 3) is True, "dead cell born on exactly 3"
    assert core.will_live(False, 2) is False, "dead cell stays dead on 2"


@check("next_generation: block is a still life")
def _():
    assert core.next_generation(BLOCK) == BLOCK, "a block should never change"


@check("next_generation: blinker oscillates")
def _():
    assert core.next_generation(BLINKER_V) == BLINKER_H, "vertical -> horizontal"
    assert core.next_generation(BLINKER_H) == BLINKER_V, "horizontal -> vertical"


@check("next_generation does not mutate the input")
def _():
    original = copy.deepcopy(BLINKER_V)
    core.next_generation(BLINKER_V)
    assert BLINKER_V == original, "next_generation must build a NEW grid, not edit the old one"


def main() -> int:
    passed = 0
    for name, fn in CHECKS:
        try:
            fn()
        except NotImplementedError:
            print(f"  ··  {name}  (not implemented yet)")
        except AssertionError as err:
            print(f"  ✗   {name}  ->  {err}")
        except Exception as err:  # noqa: BLE001
            print(f"  ✗   {name}  ->  {type(err).__name__}: {err}")
        else:
            print(f"  ✓   {name}")
            passed += 1

    total = len(CHECKS)
    print(f"\n  {passed}/{total} checks passing")
    if passed == total:
        print("  🎉 It's alive — watch it run:  python app.py")
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
