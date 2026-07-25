# Solution
nums = [5, 3, 9, 1, 7]
total = sum(nums)
smallest = min(nums)
largest = max(nums)
has_nine = 9 in nums
desc = sorted(nums, reverse=True)

assert total == 25, f"total should be 25, got {total!r}"
assert smallest == 1 and largest == 9, f"got smallest={smallest!r}, largest={largest!r}"
assert has_nine is True, "9 is in nums"
assert desc == [9, 7, 5, 3, 1], f"got {desc}"
print("lists7 ok")
