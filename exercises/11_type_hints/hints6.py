# I AM NOT DONE

# Some libraries USE your annotations. @dataclass reads the annotated class
# attributes and auto-generates __init__, __repr__, __eq__, and more. (Pydantic,
# which FastAPI is built on, works the same way — this is a preview of that.)
#
#   from dataclasses import dataclass
#
#   @dataclass
#   class Point:
#       x: int
#       y: int
#
#   p = Point(1, 2)      # __init__ was generated from the annotations
#
# TASK: define a dataclass `User` with fields `name: str` and `age: int`, then
# create u = User("Ada", 36).

# from dataclasses import dataclass
# @dataclass
# class User:
#     ...
# u = User("Ada", 36)


assert u.name == "Ada" and u.age == 36, "the generated __init__ should set the fields"
assert User("Ada", 36) == User("Ada", 36), "dataclasses get __eq__ for free"
print("hints6 ok")
