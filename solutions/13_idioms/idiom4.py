# Solution
defaults = {"debug": False, "level": 1, "name": "app"}
overrides = {"level": 3, "verbose": True}
settings = {**defaults, **overrides}

assert settings == {"debug": False, "level": 3, "name": "app", "verbose": True}, f"got {settings}"
assert defaults == {"debug": False, "level": 1, "name": "app"}, "defaults must be unchanged"
print("idiom4 ok")
