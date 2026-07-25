# Solution
config = {"debug": False, "level": 1}
config.update({"level": 2, "name": "app"})
was_debug = config.pop("debug")
del config["level"]

assert was_debug is False, f"popped debug value should be False, got {was_debug!r}"
assert config == {"name": "app"}, f"got {config}"
print("dicts5 ok")
