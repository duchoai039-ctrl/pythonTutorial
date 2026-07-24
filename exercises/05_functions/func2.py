# I AM NOT DONE

# A function with no `return` statement automatically returns None. Functions
# like this are used for their SIDE EFFECTS (changing something, printing, ...)
# rather than for a value.
#
# TASK: define remember(item) that appends `item` to the module-level list
# `history` and returns nothing (no return statement).

history = []
# def remember(item):
#     ...


result = remember("a")

assert result is None, "a function with no return statement gives None"
assert history == ["a"], f"history should be ['a'], got {history}"
print("func2 ok")
