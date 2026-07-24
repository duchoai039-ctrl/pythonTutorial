# I AM NOT DONE

# Functions use `def`, a colon, and an indented body — no braces, no return
# type. `return` sends a value back to the caller.
#
#     def add(a, b):
#         return a + b
#
# TASK: define greet(name) that returns the string "Hello, <name>!"
#   e.g. greet("Ada") -> "Hello, Ada!"

# def greet(name):
#     return ...


assert greet("Ada") == "Hello, Ada!", f'got {greet("Ada")!r}'
assert greet("Bob") == "Hello, Bob!", f'got {greet("Bob")!r}'
print("func1 ok")
