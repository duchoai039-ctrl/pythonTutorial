# I AM NOT DONE

# Strings are IMMUTABLE. You cannot change a character in place —
#     word[0] = "J"     raises TypeError.
# Instead, string methods RETURN A NEW string and leave the original alone,
# so you have to capture the result.
#
# TASK: given greeting = "hello", WITHOUT mutating it in place:
#   1. Set `shout` to an UPPERCASE copy of greeting.
#   2. Set `swapped` to greeting with every "l" replaced by "L".
#   (Afterwards, greeting itself must still be "hello".)

greeting = "hello"
# shout = ...
# swapped = ...


assert shout == "HELLO", f'shout should be "HELLO", got {shout!r}'
assert swapped == "heLLo", f'swapped should be "heLLo", got {swapped!r}'
assert greeting == "hello", "the original string must be unchanged"
print("strings2 ok")
