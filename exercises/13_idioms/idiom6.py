# I AM NOT DONE

# The flip side of *args/**kwargs (Chapter 5). At the CALL site, `*` spreads a
# list into positional arguments and `**` spreads a dict into keyword arguments:
#
#   def point(x, y): ...
#   coords = [3, 4]
#   point(*coords)                 # same as point(3, 4)
#   opts = {"x": 3, "y": 4}
#   point(**opts)                  # same as point(x=3, y=4)
#
# TASK: given the function `describe` and the data below:
#   1. `from_list` = call describe by spreading `args_list` positionally.
#   2. `from_dict` = call describe by spreading `kwargs_dict` as keywords.

def describe(name, age):
    return f"{name} is {age}"

args_list = ["Ada", 36]
kwargs_dict = {"name": "Bob", "age": 40}
# from_list = describe(...)
# from_dict = describe(...)


assert from_list == "Ada is 36", f"got {from_list!r}"
assert from_dict == "Bob is 40", f"got {from_dict!r}"
print("idiom6 ok")
