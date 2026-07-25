# I AM NOT DONE

# Looking up a MISSING key with d[key] raises KeyError. Often you'd rather get
# a fallback instead of an exception — that's what .get() is for:
#
#   d.get(key)            # returns None if key is missing (no error)
#   d.get(key, default)   # returns default if key is missing
#
# TASK: given stock = {"apples": 5}:
#   1. Set `apples` to the apples count by direct lookup.
#   2. Set `bananas` to the bananas count, defaulting to 0 when missing.
#   3. Set `pears` to stock.get("pears") with NO default (so it should be None).

stock = {"apples": 5}
# apples = ...
# bananas = ...
# pears = ...


assert apples == 5, f"got {apples!r}"
assert bananas == 0, f"missing key should default to 0, got {bananas!r}"
assert pears is None, f".get with no default returns None, got {pears!r}"
print("dicts2 ok")
