# I AM NOT DONE

# `from module import name` pulls specific names in, so you can use them
# WITHOUT the module prefix. Add `as` to rename an import:
#
#   from math import sqrt
#   sqrt(9)              # 3.0   (no "math." needed)
#   import statistics as stats   # alias example
#
# TASK: from the math module,
#   1. import factorial and gcd (both in one from-import).
#   2. set `fact5` to factorial(5) and `g` to gcd(12, 18).

# from math import ...
# fact5 = ...
# g = ...


assert fact5 == 120, f"factorial(5) is 120, got {fact5!r}"
assert g == 6, f"gcd(12, 18) is 6, got {g!r}"
print("mod2 ok")
