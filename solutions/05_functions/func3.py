# Solution
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"


assert greet("Ada") == "Hello, Ada!", "default greeting should be 'Hello'"
assert greet("Ada", "Hi") == "Hi, Ada!", "positional override"
assert greet("Ada", greeting="Hey") == "Hey, Ada!", "keyword argument"
print("func3 ok")
