# Solution
from dataclasses import dataclass


@dataclass
class User:
    name: str
    age: int


u = User("Ada", 36)

assert u.name == "Ada" and u.age == 36, "the generated __init__ should set the fields"
assert User("Ada", 36) == User("Ada", 36), "dataclasses get __eq__ for free"
print("hints6 ok")
