# I AM NOT DONE

# Merging and removing:
#   d.update(other)   merge another dict in, overwriting on key conflicts
#   d.pop(key)        remove key and RETURN its value
#   del d[key]        remove key (no return value)
#
# TASK: given config = {"debug": False, "level": 1}:
#   1. update it with {"level": 2, "name": "app"}.
#   2. pop "debug", storing its value in `was_debug`.
#   3. del the "level" entry.
#   After all three, config should be {"name": "app"}.

config = {"debug": False, "level": 1}
# config.update(...)
# was_debug = config.pop(...)
# del config[...]


assert was_debug is False, f"popped debug value should be False, got {was_debug!r}"
assert config == {"name": "app"}, f"got {config}"
print("dicts5 ok")
