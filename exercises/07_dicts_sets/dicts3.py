# I AM NOT DONE

# Iterating a dict yields its KEYS. For the others, ask explicitly:
#   for k in d:            ...   # keys
#   for v in d.values():   ...   # values
#   for k, v in d.items(): ...   # key/value pairs
#
# Since Python 3.7 a dict keeps its INSERTION ORDER, so these come out in the
# order you added them.
#
# TASK: given prices = {"pen": 2, "book": 5, "cup": 3}:
#   1. Set `names` to a list of the keys (insertion order).
#   2. Set `total` to the sum of the values.
#   3. Build `pairs` as ["pen=2", "book=5", "cup=3"] using .items().

prices = {"pen": 2, "book": 5, "cup": 3}
# names = ...
# total = ...
pairs = []
# for name, price in prices.items():
#     pairs.append(...)


assert names == ["pen", "book", "cup"], f"got {names}"
assert total == 10, f"got {total!r}"
assert pairs == ["pen=2", "book=5", "cup=3"], f"got {pairs}"
print("dicts3 ok")
