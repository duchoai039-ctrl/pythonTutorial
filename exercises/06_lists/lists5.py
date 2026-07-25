# I AM NOT DONE

# Tuples are like lists but IMMUTABLE — once created they can't be changed.
# They are written with commas; the parentheses are usually optional:
#
#   point = (3, 4)        pair = 3, 4        # same thing
#
# One gotcha: a ONE-element tuple needs a trailing comma, or it isn't a tuple:
#
#   solo = (42,)   # a 1-tuple      NOT  (42), which is just the int 42
#
# TASK:
#   1. Create a tuple `point` holding 3 and 4.
#   2. Unpack it into `x` and `y`.
#   3. Create a one-element tuple `solo` containing just 42.

# point = ...
# x, y = ...
# solo = ...


assert point == (3, 4), f"point should be (3, 4), got {point!r}"
assert (x, y) == (3, 4), f"got x={x!r}, y={y!r}"
assert solo == (42,) and len(solo) == 1, f"solo should be a 1-tuple, got {solo!r}"
print("lists5 ok")
