# Solution
words = ["hi", "hey", "hello"]
pairs = [("a", 1), ("b", 2)]
lengths = {w: len(w) for w in words}
as_dict = {key: value for key, value in pairs}

assert lengths == {"hi": 2, "hey": 3, "hello": 5}, f"got {lengths}"
assert as_dict == {"a": 1, "b": 2}, f"got {as_dict}"
print("comp4 ok")
