# Solution
stock = {"apples": 5}
apples = stock["apples"]
bananas = stock.get("bananas", 0)
pears = stock.get("pears")

assert apples == 5, f"got {apples!r}"
assert bananas == 0, f"missing key should default to 0, got {bananas!r}"
assert pears is None, f".get with no default returns None, got {pears!r}"
print("dicts2 ok")
