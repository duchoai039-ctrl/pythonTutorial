# I AM NOT DONE

# Looping with an index the un-Pythonic way is `for i in range(len(x))`.
# The idiomatic way is enumerate(), which hands you (index, value) pairs:
#
#   for i, value in enumerate(items):
#       ...
#
# (Use enumerate(items, start=1) to make the index begin at 1.)
#
# TASK: given letters = ["a", "b", "c"], build `indexed` so it becomes
#   ["0:a", "1:b", "2:c"]
# by looping with enumerate and appending an "index:letter" string each time.

letters = ["a", "b", "c"]
indexed = []
# for i, letter in enumerate(letters):
#     indexed.append(...)


assert indexed == ["0:a", "1:b", "2:c"], f"got {indexed}"
print("flow5 ok")
