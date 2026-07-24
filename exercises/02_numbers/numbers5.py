# I AM NOT DONE

# Surprise: `and` / `or` do NOT return True/False. They return one of the
# actual OPERANDS, and they short-circuit (stop as soon as the answer is known):
#
#   x or y    ->  x if x is truthy, otherwise y
#   x and y   ->  x if x is falsy,  otherwise y
#
# That makes `or` a neat "use this, or a default if it's empty" tool.
#
# TASK:
#   1. `name` is an empty string. Use `or` to set `display` to `name` when it
#      is non-empty, otherwise the string "Anonymous".
#   2. Set `first_truthy` to the value of:  0 or "" or "found" or "later"

name = ""
# display = ...
# first_truthy = ...


assert display == "Anonymous", f'expected "Anonymous", got {display!r}'
assert first_truthy == "found", f"`or` returns the first truthy operand, got {first_truthy!r}"
print("numbers5 ok")
