# Solution
people = [
    {"name": "Ada", "age": 36},
    {"name": "Bob", "age": 40},
    {"name": "Cara", "age": 25},
]
by_age = sorted(people, key=lambda p: p["age"])
oldest = max(people, key=lambda p: p["age"])
names_by_age = [p["name"] for p in by_age]

assert [p["name"] for p in by_age] == ["Cara", "Ada", "Bob"], f"got {by_age}"
assert oldest["name"] == "Bob", f"got {oldest}"
assert names_by_age == ["Cara", "Ada", "Bob"], f"got {names_by_age}"
print("idiom2 ok")
