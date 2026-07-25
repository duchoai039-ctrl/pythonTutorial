# Solution
words = ["apple", "avocado", "banana", "cherry", "coconut"]
by_letter = {}
for w in words:
    by_letter.setdefault(w[0], []).append(w)

assert by_letter == {
    "a": ["apple", "avocado"],
    "b": ["banana"],
    "c": ["cherry", "coconut"],
}, f"got {by_letter}"
print("data4 ok")
