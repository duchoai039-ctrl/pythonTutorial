# I AM NOT DONE

# A lambda is a small ANONYMOUS function written inline as an expression:
#
#   square = lambda n: n * n      # same as: def square(n): return n * n
#   square(5)                     # 25
#
# Lambdas are for SHORT throwaway functions, almost always passed to another
# function (you'll see the real use in the next exercise). For anything with a
# name or more than one expression, use def.
#
# TASK:
#   1. `double` = a lambda that returns its single argument times 2.
#   2. `add` = a lambda taking two arguments and returning their sum.

# double = ...
# add = ...


assert double(21) == 42, f"got {double(21)!r}"
assert add(3, 4) == 7, f"got {add(3, 4)!r}"
print("idiom1 ok")
