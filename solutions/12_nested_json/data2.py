# Solution
inventory = {
    "apple": {"qty": 10, "price": 3},
    "banana": {"qty": 2, "price": 1},
}
apple_qty = inventory["apple"]["qty"]
inventory["banana"]["qty"] += 5

assert apple_qty == 10, f"got {apple_qty!r}"
assert inventory["banana"]["qty"] == 7, f'banana qty should be 7, got {inventory["banana"]["qty"]}'
print("data2 ok")
