# Solution
empty_is_falsy = bool([])
text_is_truthy = bool("hi")
total = True + True + False

assert empty_is_falsy is False, "bool([]) is False"
assert text_is_truthy is True, 'bool("hi") is True'
assert total == 2, f"True + True + False == 2, got {total!r}"
print("numbers4 ok")
