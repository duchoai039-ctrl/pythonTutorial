# I AM NOT DONE

# To return several values at once, return a tuple; the caller unpacks it
# (just like the multiple assignment from Chapter 1).
#
#     def stats(nums):
#         return min(nums), max(nums)
#     lo, hi = stats([3, 1, 2])
#
# TASK: define split_div(a, b) that returns a tuple of (quotient, remainder),
# where quotient uses // (floor division) and remainder uses % (modulo).

# def split_div(a, b):
#     return ...


q, r = split_div(17, 5)
assert (q, r) == (3, 2), f"expected (3, 2), got {(q, r)}"
print("func5 ok")
