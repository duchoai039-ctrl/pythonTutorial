# Solution
data = {"items": [10, 20]}
try:
    value = data["items"][5]
except (KeyError, IndexError):
    value = "missing"

assert value == "missing", f'index 5 is out of range, expected "missing", got {value!r}'
print("err3 ok")
