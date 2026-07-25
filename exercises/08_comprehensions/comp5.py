# I AM NOT DONE

# A set comprehension uses braces and a single expression — the result holds
# only the DISTINCT values:
#
#     {len(w) for w in words}    # the distinct word lengths
#
# TASK: given words = ["bob", "amy", "sam", "jo", "kai"]:
#   1. `distinct_lengths` = the set of distinct word lengths.
#   2. `first_letters`    = the set of first letters (w[0]).

words = ["bob", "amy", "sam", "jo", "kai"]
# distinct_lengths = ...
# first_letters = ...


assert distinct_lengths == {2, 3}, f"got {distinct_lengths}"
assert first_letters == {"b", "a", "s", "j", "k"}, f"got {first_letters}"
print("comp5 ok")
