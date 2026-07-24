# I AM NOT DONE

# Variadic parameters:
#   *args    collects extra POSITIONAL arguments into a tuple
#   **kwargs collects extra KEYWORD arguments into a dict
#
#     def f(*args, **kwargs):
#         ...   # args is a tuple, kwargs is a dict
#
# TASK:
#   1. define total(*nums) that returns the sum of all its arguments.
#      total() -> 0,  total(1, 2, 3) -> 6.   (The builtin sum() helps.)
#   2. define count_kwargs(**attrs) that returns how many keyword arguments
#      were passed.

# def total(*nums):
#     return ...
# def count_kwargs(**attrs):
#     return ...


assert total() == 0, "sum of no arguments is 0"
assert total(1, 2, 3) == 6, "sum of 1, 2, 3 is 6"
assert count_kwargs(id="x", cls="y") == 2, "two keyword args were passed"
print("func6 ok")
