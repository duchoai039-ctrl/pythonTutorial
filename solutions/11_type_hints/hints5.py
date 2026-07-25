# Solution
def shout(text: str) -> int:
    return text.upper()   # returns a str, despite the -> int annotation!


actual_type = type(shout("hi"))
declared_return = shout.__annotations__["return"]

assert actual_type is str, "at runtime it's really a str — hints aren't enforced"
assert declared_return is int, "but the annotation still claims int"
print("hints5 ok")
