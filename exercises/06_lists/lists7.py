# I AM NOT DONE

# Builtins that work on any list: len(), sum(), min(), max(), and sorted().
# `in` tests membership. sorted() takes keyword args like reverse=True
# (remember keyword arguments from the functions chapter).
#
# TASK: given nums = [5, 3, 9, 1, 7]:
#   1. Set `total`, `smallest`, `largest` to the sum, min, and max.
#   2. Set `has_nine` to whether 9 is in nums.
#   3. Set `desc` to a NEW list of nums sorted in DESCENDING order
#      (hint: sorted(nums, reverse=True)).

nums = [5, 3, 9, 1, 7]
# total = ...
# smallest = ...
# largest = ...
# has_nine = ...
# desc = ...


assert total == 25, f"total should be 25, got {total!r}"
assert smallest == 1 and largest == 9, f"got smallest={smallest!r}, largest={largest!r}"
assert has_nine is True, "9 is in nums"
assert desc == [9, 7, 5, 3, 1], f"got {desc}"
print("lists7 ok")
