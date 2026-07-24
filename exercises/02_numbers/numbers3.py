# I AM NOT DONE

# Two more Python surprises about numbers:
#
#   * ints have UNLIMITED precision — they never overflow. 2 ** 100 just works.
#   * you convert between types explicitly with int(), float(), str():
#         int("256")  parses a string        -> 256
#         int(3.9)    truncates toward zero   -> 3   (it does NOT round)
#
# TASK:
#   1. Set `big` to 2 raised to the 100th power.
#   2. Parse the string "256" into the integer `parsed`.
#   3. Truncate the float 3.9 down to the int `truncated` using int().

# big = ...
# parsed = ...
# truncated = ...


assert big == 1267650600228229401496703205376, "big should be 2 ** 100"
assert parsed == 256 and isinstance(parsed, int), f"parsed should be int 256, got {parsed!r}"
assert truncated == 3, f"int(3.9) truncates toward zero -> 3, got {truncated!r}"
print("numbers3 ok")
