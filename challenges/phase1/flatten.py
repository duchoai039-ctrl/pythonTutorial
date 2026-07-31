# CHALLENGE — flatten  (the hard one)
#
# No scaffolding on purpose. Read the problem, pick your approach, make the
# tests pass.  python flatten.py
#
# Think about: the nesting can be ANY depth, so you can't just write two or three
# loops. What technique lets a function handle a structure that contains smaller
# copies of the same structure? (You may want to check `isinstance(x, list)`.)

def flatten(items: list) -> list:
    """Flatten an arbitrarily nested list of ints into a single flat list,
    preserving left-to-right order. Only lists nest; every non-list leaf is an
    int. Empty lists contribute nothing.

    Example: flatten([1, [2, [3, 4]], 5]) -> [1, 2, 3, 4, 5]
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert flatten([]) == []
    assert flatten([1, 2, 3]) == [1, 2, 3]
    assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
    assert flatten([[[[1]]], 2]) == [1, 2]
    assert flatten([1, [], [2, []], 3]) == [1, 2, 3]
    print("flatten ok")
