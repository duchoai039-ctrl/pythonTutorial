# Solution
prices = {"pen": 2, "book": 5, "cup": 3}
names = list(prices)               # or list(prices.keys())
total = sum(prices.values())
pairs = []
for name, price in prices.items():
    pairs.append(f"{name}={price}")

assert names == ["pen", "book", "cup"], f"got {names}"
assert total == 10, f"got {total!r}"
assert pairs == ["pen=2", "book=5", "cup=3"], f"got {pairs}"
print("dicts3 ok")
