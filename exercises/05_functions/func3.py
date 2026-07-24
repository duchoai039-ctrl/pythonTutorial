# I AM NOT DONE

# Default arguments let callers omit them. Keyword arguments let callers pass
# by name, in any order.
#
#     def power(base, exp=2):
#         return base ** exp
#     power(3)          # 9   (exp uses its default)
#     power(3, exp=3)   # 27  (passed by keyword)
#
# TASK: define greet(name, greeting="Hello") that returns
#   "<greeting>, <name>!"

# def greet(name, greeting="Hello"):
#     return ...


assert greet("Ada") == "Hello, Ada!", "default greeting should be 'Hello'"
assert greet("Ada", "Hi") == "Hi, Ada!", "positional override"
assert greet("Ada", greeting="Hey") == "Hey, Ada!", "keyword argument"
print("func3 ok")
