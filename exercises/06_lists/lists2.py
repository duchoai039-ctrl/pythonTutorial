# I AM NOT DONE

# The core list methods (all mutate the list in place):
#   .append(x)      add ONE item to the end
#   .extend([...])  add EACH item of an iterable to the end
#   .insert(i, x)   insert x so it ends up at index i
#   .pop()          remove AND return the last item (or .pop(i) for index i)
#   .remove(x)      delete the first item equal to x
#
# TASK: starting from letters = ["a", "b"]:
#   1. extend it with ["c", "d"].
#   2. insert "z" at the front (index 0).
#   3. pop the LAST item off, storing it in `last`.

letters = ["a", "b"]
# letters.extend(...)
# letters.insert(...)
# last = letters.pop()


assert letters == ["z", "a", "b", "c"], f"got {letters}"
assert last == "d", f"last should be 'd', got {last!r}"
print("lists2 ok")
