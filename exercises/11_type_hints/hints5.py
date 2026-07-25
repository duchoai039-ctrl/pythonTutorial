# I AM NOT DONE

# The crucial thing to internalise: Python does NOT check type hints at runtime.
# A function annotated `-> int` can return a str and Python runs it happily.
# Only external tools (mypy, your editor) or libraries act on hints.
#
# The function below claims to return int, but its body returns a str. Do NOT
# "fix" it — instead observe what really happens.
#
# TASK:
#   1. Set `actual_type` to the ACTUAL runtime type of shout("hi")
#      (hint: type(...)).
#   2. Set `declared_return` to what the annotation CLAIMS the return type is
#      (hint: shout.__annotations__["return"]).

def shout(text: str) -> int:
    return text.upper()   # returns a str, despite the -> int annotation!

# actual_type = ...
# declared_return = ...


assert actual_type is str, "at runtime it's really a str — hints aren't enforced"
assert declared_return is int, "but the annotation still claims int"
print("hints5 ok")
