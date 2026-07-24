# Solution
letters = ["a", "b", "c"]
indexed = []
for i, letter in enumerate(letters):
    indexed.append(f"{i}:{letter}")

assert indexed == ["0:a", "1:b", "2:c"], f"got {indexed}"
print("flow5 ok")
