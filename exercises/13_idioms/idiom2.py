# I AM NOT DONE

# The most common place you'll use a lambda: telling sorted(), min(), or max()
# HOW to compare items, via the `key=` argument. The key function is called on
# each item, and its result is what gets compared.
#
#   sorted(words, key=len)                  # by length
#   sorted(people, key=lambda p: p["age"])  # by a dict field
#   max(people, key=lambda p: p["age"])     # the person with the biggest age
#
# TASK: given `people` (a list of dicts):
#   1. `by_age` = people sorted by their "age", ascending.
#   2. `oldest` = the person with the greatest "age" (use max with key=).
#   3. `names_by_age` = just the names, ordered youngest to oldest.

people = [
    {"name": "Ada", "age": 36},
    {"name": "Bob", "age": 40},
    {"name": "Cara", "age": 25},
]
# by_age = ...
# oldest = ...
# names_by_age = ...


assert [p["name"] for p in by_age] == ["Cara", "Ada", "Bob"], f"got {by_age}"
assert oldest["name"] == "Bob", f"got {oldest}"
assert names_by_age == ["Cara", "Ada", "Bob"], f"got {names_by_age}"
print("idiom2 ok")
