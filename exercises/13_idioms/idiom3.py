# I AM NOT DONE

# zip pairs up items from several iterables, position by position, stopping at
# the shortest one:
#
#   list(zip([1, 2], ["x", "y"]))   # [(1, 'x'), (2, 'y')]
#   for a, b in zip(xs, ys): ...    # walk two lists in parallel
#
# It's the idiomatic way to combine two related sequences.
#
# TASK: given `names` and `scores`:
#   1. `pairs` = a list of (name, score) tuples.
#   2. `as_dict` = a dict mapping each name to its score (hint: dict(zip(...))).
#   3. `labeled` = ["Ada:90", "Bob:85", "Cara:95"] built by zipping the two.

names = ["Ada", "Bob", "Cara"]
scores = [90, 85, 95]
# pairs = ...
# as_dict = ...
# labeled = ...


assert pairs == [("Ada", 90), ("Bob", 85), ("Cara", 95)], f"got {pairs}"
assert as_dict == {"Ada": 90, "Bob": 85, "Cara": 95}, f"got {as_dict}"
assert labeled == ["Ada:90", "Bob:85", "Cara:95"], f"got {labeled}"
print("idiom3 ok")
