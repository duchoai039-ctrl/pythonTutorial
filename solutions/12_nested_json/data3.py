# Solution
products = [
    {"name": "pen", "price": 2, "stock": 100},
    {"name": "book", "price": 8, "stock": 30},
    {"name": "cup", "price": 3, "stock": 50},
]
names = [p["name"] for p in products]
cheap = [p["name"] for p in products if p["price"] < 5]
total_stock = sum(p["stock"] for p in products)

assert names == ["pen", "book", "cup"], f"got {names}"
assert cheap == ["pen", "cup"], f"got {cheap}"
assert total_stock == 180, f"got {total_stock}"
print("data3 ok")
