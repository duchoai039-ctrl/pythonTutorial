# I AM NOT DONE

# Building nested data: a very common shape is "group items into a dict of
# lists". The setdefault trick creates the inner list the first time a key is
# seen, then appends to it:
#
#   groups.setdefault(key, []).append(item)
#
# TASK: group `words` by their first letter into `by_letter` — a dict mapping
# each first letter to the list of words starting with it (in original order).

words = ["apple", "avocado", "banana", "cherry", "coconut"]
by_letter = {}
# for w in words:
#     by_letter.setdefault(..., []).append(...)


assert by_letter == {
    "a": ["apple", "avocado"],
    "b": ["banana"],
    "c": ["cherry", "coconut"],
}, f"got {by_letter}"
print("data4 ok")
