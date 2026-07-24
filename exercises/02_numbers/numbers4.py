# I AM NOT DONE

# Every value is "truthy" or "falsy". The falsy values are few: 0, 0.0, ""
# (empty string), [] {} () (empty containers), and None. EVERYTHING else is
# truthy. bool(x) tells you which one a value is.
#
# Also: bool is a subclass of int, so True == 1 and False == 0 — and you can
# even do arithmetic with them.
#
# TASK:
#   1. Set `empty_is_falsy` to the truthiness of the empty list []  (use bool()).
#   2. Set `text_is_truthy` to the truthiness of the string "hi"    (use bool()).
#   3. Using the fact that True == 1 and False == 0, set `total` to
#      True + True + False  (yes, you can add booleans).

# empty_is_falsy = ...
# text_is_truthy = ...
# total = ...


assert empty_is_falsy is False, "bool([]) is False"
assert text_is_truthy is True, 'bool("hi") is True'
assert total == 2, f"True + True + False == 2, got {total!r}"
print("numbers4 ok")
