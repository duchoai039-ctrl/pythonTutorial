# Solution
nums = [-2, 5, -7, 3, -1, 8]
positives = [n for n in nums if n > 0]          # filter
clamped = [n if n > 0 else 0 for n in nums]     # transform each item

assert positives == [5, 3, 8], f"got {positives}"
assert clamped == [0, 5, 0, 3, 0, 8], f"got {clamped}"
print("comp3 ok")
