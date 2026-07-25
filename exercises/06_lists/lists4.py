# I AM NOT DONE

# Assigning a list to another name does NOT copy it. Both names point at the
# SAME list object, so mutating through one is visible through the other:
#
#   a = [1, 2]
#   b = a          # b is the SAME list, not a copy
#   b.append(3)    # a is now [1, 2, 3] as well!
#
# To get an INDEPENDENT copy, use a.copy()  (or a[:]  or  list(a)).
#
# TASK: given original = [1, 2]:
#   1. Make `shared` another name for the very same list as original.
#   2. Make `independent` a separate COPY of original.

original = [1, 2]
# shared = ...
# independent = ...


shared.append(3)
original.append(4)

assert original == [1, 2, 3, 4], f"mutating shared should affect original, got {original}"
assert shared is original, "shared must be the SAME object as original"
assert independent == [1, 2], f"independent should be untouched, got {independent}"
print("lists4 ok")
