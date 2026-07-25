# Solution
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}
both = a & b
either = a | b
only_a = a - b

assert both == {3, 4}, f"got {both}"
assert either == {1, 2, 3, 4, 5, 6}, f"got {either}"
assert only_a == {1, 2}, f"got {only_a}"
print("sets2 ok")
