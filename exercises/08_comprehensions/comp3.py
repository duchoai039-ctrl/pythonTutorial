# I AM NOT DONE

# Two different "if" placements — don't mix them up:
#
#   FILTER (keep some items):       [x for x in xs if cond]
#   TRANSFORM every item:           [a if cond else b for x in xs]
#
# The first drops items; the second keeps them all but changes each one.
#
# TASK: given nums = [-2, 5, -7, 3, -1, 8]:
#   1. `positives` = only the positive numbers (a FILTER).
#   2. `clamped`   = every number, but with negatives replaced by 0 (a
#      TRANSFORM using a conditional expression).

nums = [-2, 5, -7, 3, -1, 8]
# positives = ...
# clamped = ...


assert positives == [5, 3, 8], f"got {positives}"
assert clamped == [0, 5, 0, 3, 0, 8], f"got {clamped}"
print("comp3 ok")
