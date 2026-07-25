# Solution
names = ["Ada", "Bob", "Cara"]
scores = [90, 85, 95]
pairs = list(zip(names, scores))
as_dict = dict(zip(names, scores))
labeled = [f"{n}:{s}" for n, s in zip(names, scores)]

assert pairs == [("Ada", 90), ("Bob", 85), ("Cara", 95)], f"got {pairs}"
assert as_dict == {"Ada": 90, "Bob": 85, "Cara": 95}, f"got {as_dict}"
assert labeled == ["Ada:90", "Bob:85", "Cara:95"], f"got {labeled}"
print("idiom3 ok")
