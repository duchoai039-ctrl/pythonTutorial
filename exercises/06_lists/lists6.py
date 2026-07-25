# I AM NOT DONE

# Unpacking can grab "the rest" with a STARRED name, which collects the
# leftover items into a list:
#
#   first, *rest = [1, 2, 3, 4]     # first = 1,   rest = [2, 3, 4]
#   *init, last  = [1, 2, 3, 4]     # init = [1, 2, 3],  last = 4
#   a, *mid, b   = [1, 2, 3, 4]     # a = 1, mid = [2, 3], b = 4
#
# TASK: given scores = [90, 80, 70, 60]:
#   1. Unpack so `top` is the first score and `others` is the list of the rest.
#   2. Unpack so `lead` is first, `last` is last, `middle` is the list between.

scores = [90, 80, 70, 60]
# top, *others = ...
# lead, *middle, last = ...


assert top == 90 and others == [80, 70, 60], f"got top={top!r}, others={others!r}"
assert lead == 90 and middle == [80, 70] and last == 60, f"got lead={lead!r}, middle={middle!r}, last={last!r}"
print("lists6 ok")
