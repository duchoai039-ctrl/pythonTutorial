# Solution
def split_div(a, b):
    return a // b, a % b


q, r = split_div(17, 5)
assert (q, r) == (3, 2), f"expected (3, 2), got {(q, r)}"
print("func5 ok")
