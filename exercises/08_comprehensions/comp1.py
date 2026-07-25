# I AM NOT DONE

# A list comprehension builds a list by transforming each item of an iterable:
#
#     [expression for item in iterable]
#     squares = [n * n for n in range(5)]    # [0, 1, 4, 9, 16]
#
# It replaces the "make empty list, for-loop, append" pattern with one line.
#
# TASK:
#   1. `doubled` = each number in nums multiplied by 2.
#   2. `lengths` = the length of each word in words.

nums = [1, 2, 3, 4]
words = ["hi", "hey", "hello"]
# doubled = ...
# lengths = ...


assert doubled == [2, 4, 6, 8], f"got {doubled}"
assert lengths == [2, 3, 5], f"got {lengths}"
print("comp1 ok")
