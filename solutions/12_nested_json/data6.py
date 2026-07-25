# Solution
import json

raw = '{"user": {"name": "Bob", "roles": ["admin", "editor"]}, "count": 3}'
parsed = json.loads(raw)
name = parsed["user"]["name"]
first_role = parsed["user"]["roles"][0]
count = parsed["count"]

assert name == "Bob", f"got {name!r}"
assert first_role == "admin", f"got {first_role!r}"
assert count == 3, f"got {count!r}"
print("data6 ok")
