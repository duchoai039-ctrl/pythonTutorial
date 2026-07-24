# Solution
a, b = 1, 2
a, b = b, a

assert (a, b) == (2, 1), f"expected (2, 1), got {(a, b)}"
print("variables3 ok")
