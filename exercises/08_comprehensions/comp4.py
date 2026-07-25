# I AM NOT DONE

# A dict comprehension builds a dict — same idea, with a key: value expression:
#
#     {key: value for item in iterable}
#     squares = {n: n * n for n in range(4)}    # {0: 0, 1: 1, 2: 4, 3: 9}
#
# TASK:
#   1. `lengths` = a dict mapping each word to its length.
#   2. `as_dict` = a dict built from the (key, value) pairs
#      (unpack each pair: `for key, value in pairs`).

words = ["hi", "hey", "hello"]
pairs = [("a", 1), ("b", 2)]
# lengths = ...
# as_dict = ...


assert lengths == {"hi": 2, "hey": 3, "hello": 5}, f"got {lengths}"
assert as_dict == {"a": 1, "b": 2}, f"got {as_dict}"
print("comp4 ok")
