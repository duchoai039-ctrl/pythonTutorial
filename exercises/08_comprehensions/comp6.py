# I AM NOT DONE

# A generator expression looks like a comprehension but with PARENTHESES. It
# yields items lazily, one at a time, instead of building a whole list — ideal
# fed straight into sum(), max(), any(), all(), ...
#
#     total = sum(n * n for n in range(1000))   # no intermediate list built
#     any(x < 0 for x in xs)                     # True if any is negative
#
# (any() is True if at least one item is truthy; all() if every item is.)
#
# TASK: given nums = [1, 2, 3, 4, 5]:
#   1. `sum_squares`  = the sum of the squares, via a generator expression.
#   2. `any_negative` = whether any number is negative, via any(...).

nums = [1, 2, 3, 4, 5]
# sum_squares = sum(...)
# any_negative = any(...)


assert sum_squares == 55, f"1+4+9+16+25 = 55, got {sum_squares}"
assert any_negative is False, "none of the numbers are negative"
print("comp6 ok")
