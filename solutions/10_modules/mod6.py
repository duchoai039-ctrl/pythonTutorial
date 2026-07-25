# Solution
from collections import Counter

counts = Counter("banana")
most = counts.most_common(1)

assert counts["a"] == 3, f"'a' appears 3 times in banana, got {counts['a']!r}"
assert most == [("a", 3)], f"most_common(1) should be [('a', 3)], got {most!r}"
print("mod6 ok")
