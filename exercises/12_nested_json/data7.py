# I AM NOT DONE

# Put it together — parse, transform, re-serialize. This is exactly the shape of
# a tiny web handler: JSON comes in, you compute something, JSON goes out.
#
# TASK: `raw` is a JSON array of order objects.
#   1. Parse it into `orders` with json.loads.
#   2. `total` = the sum of every order's "amount".
#   3. Build `summary` = {"orders": <how many orders>, "total": <total>}.
#   4. Set `out` = the compact JSON string of `summary`.

import json

raw = '[{"id": 1, "amount": 20}, {"id": 2, "amount": 35}, {"id": 3, "amount": 45}]'
# orders = ...
# total = ...
# summary = ...
# out = ...


assert total == 100, f"got {total!r}"
assert summary == {"orders": 3, "total": 100}, f"got {summary}"
assert json.loads(out) == {"orders": 3, "total": 100}, "out should round-trip back to summary"
print("data7 ok")
