# Solution
nums = [1, 2, 3, 4]
words = ["hi", "hey", "hello"]
doubled = [n * 2 for n in nums]
lengths = [len(w) for w in words]

assert doubled == [2, 4, 6, 8], f"got {doubled}"
assert lengths == [2, 3, 5], f"got {lengths}"
print("comp1 ok")
