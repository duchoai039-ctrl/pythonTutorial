# Solution
words = ["bob", "amy", "sam", "jo", "kai"]
distinct_lengths = {len(w) for w in words}
first_letters = {w[0] for w in words}

assert distinct_lengths == {2, 3}, f"got {distinct_lengths}"
assert first_letters == {"b", "a", "s", "j", "k"}, f"got {first_letters}"
print("comp5 ok")
