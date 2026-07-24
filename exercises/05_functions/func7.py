# I AM NOT DONE

# Names assigned inside a function are LOCAL by default. A function may READ
# names from the surrounding module scope freely, but to REBIND a global name
# it must declare `global` first. (Rebinding globals is rare — usually you
# should just return a value instead.)
#
# TASK:
#   1. define scale(x) that returns x * multiplier  (only READS the global).
#   2. define bump() that adds 1 to the global `counter`  (needs `global`).

multiplier = 3
counter = 0

# def scale(x):
#     return ...
# def bump():
#     global counter
#     ...


assert scale(10) == 30, "scale should read the global multiplier"
bump()
bump()
assert counter == 2, f"counter should be 2 after two bumps, got {counter}"
print("func7 ok")
