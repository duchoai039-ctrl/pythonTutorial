# Solution
original = [1, 2]
shared = original
independent = original.copy()   # or original[:] or list(original)

shared.append(3)
original.append(4)

assert original == [1, 2, 3, 4], f"mutating shared should affect original, got {original}"
assert shared is original, "shared must be the SAME object as original"
assert independent == [1, 2], f"independent should be untouched, got {independent}"
print("lists4 ok")
