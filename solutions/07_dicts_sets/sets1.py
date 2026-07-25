# Solution
nums = [1, 2, 2, 3, 3, 3]
unique = set(nums)
count = len(unique)
has_two = 2 in unique

assert unique == {1, 2, 3}, f"got {unique}"
assert count == 3, f"got {count!r}"
assert has_two is True, "2 should be present"
print("sets1 ok")
