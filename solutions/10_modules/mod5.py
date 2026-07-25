# Solution
from shapes.circle import circle_area

a = circle_area(2)

assert round(a, 3) == 12.566, f"circle_area(2) is ~12.566, got {a!r}"
print("mod5 ok")
