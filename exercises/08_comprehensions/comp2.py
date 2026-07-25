# I AM NOT DONE

# Add `if condition` at the END to KEEP only the items that match — this is
# filtering:
#
#     evens = [n for n in range(10) if n % 2 == 0]
#
# TASK:
#   1. `evens` = only the even numbers from nums.
#   2. `long_words` = only the words with length 4 or more.

nums = [5, 12, 7, 20, 3, 18]
words = ["a", "spam", "hi", "eggs", "no"]
# evens = ...
# long_words = ...


assert evens == [12, 20, 18], f"got {evens}"
assert long_words == ["spam", "eggs"], f"got {long_words}"
print("comp2 ok")
