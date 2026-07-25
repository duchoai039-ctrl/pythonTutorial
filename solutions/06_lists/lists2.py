# Solution
letters = ["a", "b"]
letters.extend(["c", "d"])
letters.insert(0, "z")
last = letters.pop()

assert letters == ["z", "a", "b", "c"], f"got {letters}"
assert last == "d", f"last should be 'd', got {last!r}"
print("lists2 ok")
