# Solution
from math import factorial, gcd

fact5 = factorial(5)
g = gcd(12, 18)

assert fact5 == 120, f"factorial(5) is 120, got {fact5!r}"
assert g == 6, f"gcd(12, 18) is 6, got {g!r}"
print("mod2 ok")
