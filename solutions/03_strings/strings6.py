# Solution
sentence = "the cat sat on the mat"
has_cat = "cat" in sentence
length = len(sentence)
the_count = sentence.count("the")

assert has_cat is True, '"cat" should be found in the sentence'
assert length == 22, f"length should be 22, got {length!r}"
assert the_count == 2, f'"the" appears twice, got {the_count!r}'
print("strings6 ok")
