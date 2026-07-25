# Solution
ages = {"ada": 36, "bob": 40}
ada_age = ages["ada"]
ages["cara"] = 25
ages["bob"] = 41
has_dan = "dan" in ages

assert ada_age == 36, f"got {ada_age!r}"
assert ages["cara"] == 25, f'cara should be 25, got {ages.get("cara")!r}'
assert ages["bob"] == 41, f'bob should be 41, got {ages["bob"]!r}'
assert has_dan is False, "there is no 'dan' key"
print("dicts1 ok")
