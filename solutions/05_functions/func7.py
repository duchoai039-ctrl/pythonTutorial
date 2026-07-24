# Solution
multiplier = 3
counter = 0


def scale(x):
    return x * multiplier


def bump():
    global counter
    counter += 1


assert scale(10) == 30, "scale should read the global multiplier"
bump()
bump()
assert counter == 2, f"counter should be 2 after two bumps, got {counter}"
print("func7 ok")
