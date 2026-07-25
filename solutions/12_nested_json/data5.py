# Solution
import json

data = {"name": "Ada", "active": True, "score": None, "tags": ["x", "y"]}
text = json.dumps(data)

assert '"name": "Ada"' in text, f"got {text!r}"
assert '"active": true' in text, "Python True should become JSON true"
assert '"score": null' in text, "Python None should become JSON null"
print("data5 ok")
