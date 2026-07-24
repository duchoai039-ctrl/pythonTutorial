# I AM NOT DONE

# These read almost like English:
#
#   "cat" in sentence     -> bool, substring membership
#   len(sentence)         -> number of characters
#   sentence.count("the") -> how many (non-overlapping) times "the" appears
#
# TASK: given sentence = "the cat sat on the mat":
#   1. Set `has_cat` to whether "cat" appears in the sentence.
#   2. Set `length` to the number of characters in the sentence.
#   3. Set `the_count` to how many times "the" appears.

sentence = "the cat sat on the mat"
# has_cat = ...
# length = ...
# the_count = ...


assert has_cat is True, '"cat" should be found in the sentence'
assert length == 22, f"length should be 22, got {length!r}"
assert the_count == 2, f'"the" appears twice, got {the_count!r}'
print("strings6 ok")
