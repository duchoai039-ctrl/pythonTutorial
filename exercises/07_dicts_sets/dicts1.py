# I AM NOT DONE

# A dict maps keys to values (a hash map / object / associative array by other
# names). Look up with d[key], add or update with d[key] = value, and test for
# a KEY with `in`.
#
#   ages = {"ada": 36}
#   ages["ada"]          # 36
#   ages["bob"] = 40     # add a new entry
#   "bob" in ages        # True  (checks KEYS, not values)
#
# TASK: given ages = {"ada": 36, "bob": 40}:
#   1. Set `ada_age` to ada's age by lookup.
#   2. Add "cara" with age 25.
#   3. Update bob's age to 41.
#   4. Set `has_dan` to whether "dan" is a key.

ages = {"ada": 36, "bob": 40}
# ada_age = ...
# ...
# has_dan = ...


assert ada_age == 36, f"got {ada_age!r}"
assert ages["cara"] == 25, f'cara should be 25, got {ages.get("cara")!r}'
assert ages["bob"] == 41, f'bob should be 41, got {ages["bob"]!r}'
assert has_dan is False, "there is no 'dan' key"
print("dicts1 ok")
