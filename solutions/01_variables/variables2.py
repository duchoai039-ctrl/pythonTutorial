# Solution
x = 10
x = str(x)

message = f"x is {x}"

assert x == "10", f"x should be the string '10', got {x!r}"
assert message == "x is 10", f"unexpected message: {message!r}"
print("variables2 ok")
