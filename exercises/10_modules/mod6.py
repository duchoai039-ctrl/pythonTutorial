# I AM NOT DONE

# The standard library is full of ready-made tools — importing the right one
# saves you writing it. collections.Counter counts occurrences for you (recall
# the manual counting idiom from the dicts chapter — this is the batteries-
# included version).
#
#   from collections import Counter
#   Counter("aabbc")            # Counter({'a': 2, 'b': 2, 'c': 1})
#   Counter("aabbc").most_common(1)   # [('a', 2)]
#
# TASK:
#   1. from collections import Counter
#   2. set `counts` to Counter("banana").
#   3. set `most` to counts.most_common(1).

# from collections import ...
# counts = ...
# most = ...


assert counts["a"] == 3, f"'a' appears 3 times in banana, got {counts['a']!r}"
assert most == [("a", 3)], f"most_common(1) should be [('a', 3)], got {most!r}"
print("mod6 ok")
