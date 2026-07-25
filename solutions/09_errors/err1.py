# Solution
good_text = "42"
bad_text = "oops"
good = int(good_text)
try:
    bad = int(bad_text)
except ValueError:
    bad = -1

assert good == 42, f"got {good!r}"
assert bad == -1, f"bad should fall back to -1, got {bad!r}"
print("err1 ok")
