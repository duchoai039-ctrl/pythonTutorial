# I AM NOT DONE

# When code might fail, wrap it in try/except and handle the failure instead
# of crashing. Always catch a SPECIFIC exception type, not everything.
#
#   try:
#       x = int(text)
#   except ValueError:
#       x = 0
#
# int("42") works; int("oops") raises ValueError.
#
# TASK:
#   1. Set `good` to int(good_text)  (this one won't raise).
#   2. Set `bad`  to int(bad_text), but fall back to -1 if it raises ValueError.

good_text = "42"
bad_text = "oops"
# good = ...
# try:
#     bad = ...
# except ValueError:
#     bad = -1


assert good == 42, f"got {good!r}"
assert bad == -1, f"bad should fall back to -1, got {bad!r}"
print("err1 ok")
