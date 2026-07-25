# I AM NOT DONE

# The * spread also works inside list/tuple/set literals, inlining the items of
# another iterable:
#
#   combined = [*first, *second]      # concatenate
#   framed = [0, *middle, 99]         # splice items in with extras around them
#
# TASK: given `a` and `b`:
#   1. `joined` = the items of a followed by the items of b, in one flat list.
#   2. `framed` = a list that is 0, then all of a, then 99  (from [0, *a, 99]).

a = [1, 2, 3]
b = [4, 5]
# joined = ...
# framed = ...


assert joined == [1, 2, 3, 4, 5], f"got {joined}"
assert framed == [0, 1, 2, 3, 99], f"got {framed}"
print("idiom5 ok")
