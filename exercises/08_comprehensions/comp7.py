# I AM NOT DONE

# A comprehension can have MULTIPLE `for` clauses, read left-to-right like
# nested loops. The classic use is FLATTENING a list of lists:
#
#     flat = [x for row in matrix for x in row]
#
# You can still add an `if` filter at the end.
#
# (A caution: if a comprehension turns hard to read — several clauses, nested
# logic — a plain loop is the better choice. Clarity beats cleverness. Never
# use a comprehension just for its side effects; use a for-loop for those.)
#
# TASK: given matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]:
#   1. `flat` = all nine numbers in a single flat list.
#   2. `flat_evens` = only the even numbers, flattened.

matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# flat = ...
# flat_evens = ...


assert flat == [1, 2, 3, 4, 5, 6, 7, 8, 9], f"got {flat}"
assert flat_evens == [2, 4, 6, 8], f"got {flat_evens}"
print("comp7 ok")
