# I AM NOT DONE

# Sets support algebra with operators:
#   a | b   union                (in either)
#   a & b   intersection         (in both)
#   a - b   difference           (in a but not b)
#   a ^ b   symmetric difference (in exactly one of them)
#
# TASK: given a = {1, 2, 3, 4} and b = {3, 4, 5, 6}:
#   1. Set `both`   to their intersection.
#   2. Set `either` to their union.
#   3. Set `only_a` to what's in a but not b.

a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
# both = ...
# either = ...
# only_a = ...


assert both == {3, 4}, f"got {both}"
assert either == {1, 2, 3, 4, 5, 6}, f"got {either}"
assert only_a == {1, 2}, f"got {only_a}"
print("sets2 ok")
