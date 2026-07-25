# I AM NOT DONE

# JSON is how web APIs exchange data — text that looks a lot like Python dicts
# and lists. The `json` module converts between them:
#
#   import json
#   json.dumps(obj)              # Python object -> JSON string
#   json.dumps(obj, indent=2)    # pretty-printed
#
# The type mapping matters:
#   dict <-> object   list <-> array   str <-> string   int/float <-> number
#   True/False <-> true/false          None <-> null
#
# TASK:
#   1. import the json module.
#   2. Set `text` to the compact JSON string of `data` (json.dumps(data)).

data = {"name": "Ada", "active": True, "score": None, "tags": ["x", "y"]}
# import ...
# text = ...


assert '"name": "Ada"' in text, f"got {text!r}"
assert '"active": true' in text, "Python True should become JSON true"
assert '"score": null' in text, "Python None should become JSON null"
print("data5 ok")
