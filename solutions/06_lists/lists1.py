# Solution
nums = [1, 2, 3]
nums[0] = 10
nums.append(4)
last = nums[-1]

assert nums == [10, 2, 3, 4], f"got {nums}"
assert last == 4, f"last should be 4, got {last!r}"
print("lists1 ok")
