# Solution
import json

raw = '[{"id": 1, "amount": 20}, {"id": 2, "amount": 35}, {"id": 3, "amount": 45}]'
orders = json.loads(raw)
total = sum(order["amount"] for order in orders)
summary = {"orders": len(orders), "total": total}
out = json.dumps(summary)

assert total == 100, f"got {total!r}"
assert summary == {"orders": 3, "total": 100}, f"got {summary}"
assert json.loads(out) == {"orders": 3, "total": 100}, "out should round-trip back to summary"
print("data7 ok")
