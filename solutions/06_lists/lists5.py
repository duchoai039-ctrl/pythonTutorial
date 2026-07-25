# Solution
point = (3, 4)
x, y = point
solo = (42,)

assert point == (3, 4), f"point should be (3, 4), got {point!r}"
assert (x, y) == (3, 4), f"got x={x!r}, y={y!r}"
assert solo == (42,) and len(solo) == 1, f"solo should be a 1-tuple, got {solo!r}"
print("lists5 ok")
