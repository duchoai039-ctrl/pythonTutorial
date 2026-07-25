# Solution
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [x for row in matrix for x in row]
flat_evens = [x for row in matrix for x in row if x % 2 == 0]

assert flat == [1, 2, 3, 4, 5, 6, 7, 8, 9], f"got {flat}"
assert flat_evens == [2, 4, 6, 8], f"got {flat_evens}"
print("comp7 ok")
