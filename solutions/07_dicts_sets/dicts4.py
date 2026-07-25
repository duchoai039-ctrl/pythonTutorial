# Solution
word = "banana"
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1

assert counts == {"b": 1, "a": 3, "n": 2}, f"got {counts}"
print("dicts4 ok")
