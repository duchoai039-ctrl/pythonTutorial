# I AM NOT DONE

# Looping over a list of dicts ("records") is the bread and butter of data work.
# Comprehensions (Chapter 8) make it concise.
#
# TASK: given `products` (a list of dicts):
#   1. `names` = a list of every product's "name".
#   2. `cheap` = a list of the names of products whose "price" is under 5.
#   3. `total_stock` = the sum of every product's "stock".

products = [
    {"name": "pen", "price": 2, "stock": 100},
    {"name": "book", "price": 8, "stock": 30},
    {"name": "cup", "price": 3, "stock": 50},
]
# names = ...
# cheap = ...
# total_stock = ...


assert names == ["pen", "book", "cup"], f"got {names}"
assert cheap == ["pen", "cup"], f"got {cheap}"
assert total_stock == 180, f"got {total_stock}"
print("data3 ok")
