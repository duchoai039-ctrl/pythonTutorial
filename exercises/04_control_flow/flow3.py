# I AM NOT DONE

# Python's `for` is a for-EACH loop over a sequence, not a C-style counter.
# To loop over integers, use range() — where the stop value is EXCLUSIVE:
#
#   range(5)          -> 0, 1, 2, 3, 4
#   range(2, 6)       -> 2, 3, 4, 5
#   range(0, 10, 2)   -> 0, 2, 4, 6, 8
#
# (A list grows with `.append(x)`, which adds x to the end. More on lists
# in a later chapter — you just need append here.)
#
# TASK:
#   1. Set `total` to the sum of the integers 1..100 INCLUSIVE, by looping
#      and accumulating (use a loop, not a formula).
#   2. Fill `evens` with the even numbers from 0 to 10 inclusive.

total = 0
# for i in range(...):
#     total += ...

evens = []
# for i in range(...):
#     evens.append(...)


assert total == 5050, f"sum of 1..100 is 5050, got {total}"
assert evens == [0, 2, 4, 6, 8, 10], f"got {evens}"
print("flow3 ok")
