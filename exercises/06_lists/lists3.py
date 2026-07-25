# I AM NOT DONE

# A classic trap: .sort() sorts the list IN PLACE and returns None. So
# `x = data.sort()` leaves x as None — a very common bug.
#
# If you want a NEW sorted list and to leave the original untouched, use the
# builtin sorted() instead:
#
#   data.sort()      # data is now sorted; the expression itself is None
#   sorted(data)     # returns a new sorted list; data is unchanged
#
# TASK: given data = [3, 1, 2]:
#   1. Set `new_sorted` to a NEW sorted list built from data (use sorted()).
#   2. THEN sort `data` itself in place.

data = [3, 1, 2]
# new_sorted = ...

assert new_sorted == [1, 2, 3], f"new_sorted should be [1, 2, 3], got {new_sorted!r}"
assert data == [3, 1, 2], "sorted() must NOT modify the original list"

# now sort data in place:
# data.sort()

assert data == [1, 2, 3], f"data should be sorted in place now, got {data}"
print("lists3 ok")
