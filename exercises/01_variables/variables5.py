# I AM NOT DONE

# Python has no `const` keyword. The convention is: name it in UPPER_CASE
# to signal "treat this as a constant." Nothing enforces it — it's a promise
# between programmers.
#
# `None` is Python's no-value object, similar to null / nil / None elsewhere.
# The idiomatic way to test for it is `is None`, not `== None`.
#
# TASK:
#   1. Define a constant MAX_USERS equal to 100.
#   2. Set `result` to None (we don't have an answer yet).

# MAX_USERS = ...
# result = ...


assert MAX_USERS == 100, f"MAX_USERS should be 100, got {MAX_USERS}"
assert result is None, "result should be None (use the value None)"
print("variables5 ok")
