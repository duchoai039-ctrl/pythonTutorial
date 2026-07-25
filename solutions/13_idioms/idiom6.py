# Solution
def describe(name, age):
    return f"{name} is {age}"


args_list = ["Ada", 36]
kwargs_dict = {"name": "Bob", "age": 40}
from_list = describe(*args_list)
from_dict = describe(**kwargs_dict)

assert from_list == "Ada is 36", f"got {from_list!r}"
assert from_dict == "Bob is 40", f"got {from_dict!r}"
print("idiom6 ok")
