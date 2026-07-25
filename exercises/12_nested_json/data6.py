# I AM NOT DONE

# Going the other way: json.loads parses a JSON string into Python objects. What
# you get back is ordinary dicts and lists, which you index into as usual.
#
#   obj = json.loads('{"a": 1, "b": [2, 3]}')   # {"a": 1, "b": [2, 3]}
#
# TASK: given the JSON string `raw`:
#   1. Parse it into `parsed` with json.loads.
#   2. `name`       = the user's name.
#   3. `first_role` = the first role in the user's roles list.
#   4. `count`      = the top-level count.

import json

raw = '{"user": {"name": "Bob", "roles": ["admin", "editor"]}, "count": 3}'
# parsed = ...
# name = ...
# first_role = ...
# count = ...


assert name == "Bob", f"got {name!r}"
assert first_role == "admin", f"got {first_role!r}"
assert count == 3, f"got {count!r}"
print("data6 ok")
