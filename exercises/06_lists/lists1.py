# I AM NOT DONE

# Lists are ordered, MUTABLE sequences. You index and slice them just like
# strings — but unlike strings, you can assign to change them in place.
#
#   nums = [1, 2, 3]
#   nums[0] = 10        # allowed: lists are mutable (strings were not)
#   nums.append(4)      # add one item to the end
#
# TASK: given nums = [1, 2, 3]:
#   1. Change the first element to 10.
#   2. Append 4 to the end.
#   3. Set `last` to the final element using a NEGATIVE index.

nums = [1, 2, 3]
# nums[0] = ...
# nums.append(...)
# last = ...


assert nums == [10, 2, 3, 4], f"got {nums}"
assert last == 4, f"last should be 4, got {last!r}"
print("lists1 ok")
