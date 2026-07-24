# I AM NOT DONE

# A name in Python is just a label bound to an object. You can rebind that
# label to a value of a completely different type whenever you like — the
# language won't stop you (this is what "dynamically typed" means).
#
# TASK:
#   1. Reassign `x` so it becomes the STRING "10" instead of the int 10.
#      (Hint: str(...) converts a value to its string form.)
#   2. `message` is built with an f-string — leave it as-is and make it pass.

x = 10

# reassign x to its string form here:


message = f"x is {x}"

assert x == "10", f"x should be the string '10', got {x!r}"
assert message == "x is 10", f"unexpected message: {message!r}"
print("variables2 ok")
