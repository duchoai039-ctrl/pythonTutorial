# Solution
history = []


def remember(item):
    history.append(item)


result = remember("a")

assert result is None, "a function with no return statement gives None"
assert history == ["a"], f"history should be ['a'], got {history}"
print("func2 ok")
