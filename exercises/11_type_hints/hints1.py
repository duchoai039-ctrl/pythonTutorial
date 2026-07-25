# I AM NOT DONE

# Type hints are OPTIONAL labels on variables and functions. Python does NOT
# enforce them at runtime — they're for humans, editors, type checkers (mypy),
# and libraries like FastAPI. You can still assign a "wrong" value and Python
# won't complain.
#
#   count: int = 0                       # variable annotation
#   def greet(name: str) -> str: ...     # params and return type
#
# Annotations are just data: Python stores them in __annotations__ so tools
# (and these checks) can read them.
#
# TASK:
#   1. Annotate `title` as a str, with the value "Book".
#   2. Define add(a, b) so both parameters are annotated int and the return
#      type is int, and it returns a + b.

# title: ... = "Book"
# def add(a: ..., b: ...) -> ...:
#     return a + b


assert __annotations__["title"] is str, "title should be annotated as str"
assert add.__annotations__ == {"a": int, "b": int, "return": int}, f"got {add.__annotations__}"
assert add(2, 3) == 5
print("hints1 ok")
