# I AM NOT DONE

# A very common task: counting occurrences. The idiomatic one-liner uses .get
# with a default of 0:
#
#   counts[item] = counts.get(item, 0) + 1
#
# (The standard library's collections.Counter does this for you, but it's worth
# knowing the pattern first.)
#
# TASK: count how many times each letter appears in word = "banana", filling
# the dict `counts` so it becomes {"b": 1, "a": 3, "n": 2}.

word = "banana"
counts = {}
# for ch in word:
#     counts[ch] = ...


assert counts == {"b": 1, "a": 3, "n": 2}, f"got {counts}"
print("dicts4 ok")
