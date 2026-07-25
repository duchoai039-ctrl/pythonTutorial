# Solution
nums = [5, 12, 7, 20, 3, 18]
words = ["a", "spam", "hi", "eggs", "no"]
evens = [n for n in nums if n % 2 == 0]
long_words = [w for w in words if len(w) >= 4]

assert evens == [12, 20, 18], f"got {evens}"
assert long_words == ["spam", "eggs"], f"got {long_words}"
print("comp2 ok")
