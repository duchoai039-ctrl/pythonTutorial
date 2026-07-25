# I AM NOT DONE

# When a dict's values are themselves lists or dicts, you index further in — and
# because the inner containers are mutable, you can change them in place.
#
#   team = {"devs": ["ada", "bob"]}
#   team["devs"][0]            # "ada"
#   team["devs"].append("dan") # mutates the inner list
#
# TASK: given `inventory` (a dict of dicts):
#   1. `apple_qty` = the apple's "qty".
#   2. Increase the banana's "qty" by 5, mutating the nested dict in place.

inventory = {
    "apple": {"qty": 10, "price": 3},
    "banana": {"qty": 2, "price": 1},
}
# apple_qty = ...
# (bump the banana qty by 5)


assert apple_qty == 10, f"got {apple_qty!r}"
assert inventory["banana"]["qty"] == 7, f'banana qty should be 7, got {inventory["banana"]["qty"]}'
print("data2 ok")
