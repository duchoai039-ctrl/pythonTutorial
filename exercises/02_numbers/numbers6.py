# I AM NOT DONE

# Python lets you CHAIN comparisons the way maths does:
#
#   0 < x < 10     means     (0 < x) and (x < 10)
#
# Most languages reject this (there, `0 < x < 10` would compare a bool to 10).
# In Python it's idiomatic — use it.
#
# TASK:
#   1. Set `in_range` to whether `x` lies strictly between 0 and 100, written
#      as a SINGLE chained comparison.
#   2. Set `both` to whether x is even AND greater than 10 (combine % and and).

x = 42
# in_range = ...
# both = ...


assert in_range is True, "42 is strictly between 0 and 100"
assert both is True, "42 is even and greater than 10"
print("numbers6 ok")
