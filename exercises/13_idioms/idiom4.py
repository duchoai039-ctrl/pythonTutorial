# I AM NOT DONE

# Merge dicts with the ** "spread". Keys from later dicts WIN on conflict, and
# the result is a NEW dict — the originals are untouched:
#
#   merged = {**defaults, **overrides}
#
# (Python 3.9+ also spells this  defaults | overrides.)
#
# TASK: given `defaults` and `overrides`:
#   1. `settings` = defaults merged with overrides (overrides win).
#   2. Do it without mutating `defaults` — the last assert checks it's unchanged.

defaults = {"debug": False, "level": 1, "name": "app"}
overrides = {"level": 3, "verbose": True}
# settings = ...


assert settings == {"debug": False, "level": 3, "name": "app", "verbose": True}, f"got {settings}"
assert defaults == {"debug": False, "level": 1, "name": "app"}, "defaults must be unchanged"
print("idiom4 ok")
