# I AM NOT DONE

# Two workhorses for turning strings into lists and back:
#
#   "a,b,c".split(",")   ->  ["a", "b", "c"]
#   ",".join(["a","b"])  ->  "a,b"
#
# The surprising part for newcomers: join is a method on the SEPARATOR, and it
# takes the list. You write  sep.join(items), NOT  items.join(sep).
#
# TASK: given csv = "red,green,blue":
#   1. Set `parts` to the list of the three colour strings.
#   2. Set `joined` to those parts re-joined with " | " between them
#      (expected: "red | green | blue").

csv = "red,green,blue"
# parts = ...
# joined = ...


assert parts == ["red", "green", "blue"], f"parts should be the 3 colours, got {parts!r}"
assert joined == "red | green | blue", f'joined should be "red | green | blue", got {joined!r}'
print("strings4 ok")
