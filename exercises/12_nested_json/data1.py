# I AM NOT DONE

# Real-world data — especially from web APIs — is DEEPLY NESTED: lists of dicts,
# dicts of lists, dicts of dicts. You reach in by chaining [] indexing, mixing
# integer indices (for lists) and keys (for dicts).
#
#   users = [{"name": "Ada", "age": 36}, {"name": "Bob", "age": 40}]
#   users[0]["name"]     # "Ada"   -> list index, then dict key
#
# TASK: given the `users` list of dicts:
#   1. `first_name` = the name of the first user.
#   2. `second_age` = the age of the second user.

users = [{"name": "Ada", "age": 36}, {"name": "Bob", "age": 40}]
# first_name = ...
# second_age = ...


assert first_name == "Ada", f"got {first_name!r}"
assert second_age == 40, f"got {second_age!r}"
print("data1 ok")
