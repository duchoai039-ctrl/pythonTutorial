# I AM NOT DONE

# A set is an unordered collection of UNIQUE items. Membership tests are fast.
#
#   s = {1, 2, 3}
#   empty = set()        # NOTE: {} is an empty DICT, not a set!
#
# Passing a list to set() drops duplicates — the classic dedup trick.
#
# TASK: given nums = [1, 2, 2, 3, 3, 3]:
#   1. Set `unique` to the set of nums (duplicates removed).
#   2. Set `count` to how many distinct values there are.
#   3. Set `has_two` to whether 2 is in unique.

nums = [1, 2, 2, 3, 3, 3]
# unique = ...
# count = ...
# has_two = ...


assert unique == {1, 2, 3}, f"got {unique}"
assert count == 3, f"got {count!r}"
assert has_two is True, "2 should be present"
print("sets1 ok")
