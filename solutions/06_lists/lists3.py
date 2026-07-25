# Solution
data = [3, 1, 2]
new_sorted = sorted(data)

assert new_sorted == [1, 2, 3], f"new_sorted should be [1, 2, 3], got {new_sorted!r}"
assert data == [3, 1, 2], "sorted() must NOT modify the original list"

data.sort()

assert data == [1, 2, 3], f"data should be sorted in place now, got {data}"
print("lists3 ok")
