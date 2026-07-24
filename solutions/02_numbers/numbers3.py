# Solution
big = 2 ** 100
parsed = int("256")
truncated = int(3.9)

assert big == 1267650600228229401496703205376, "big should be 2 ** 100"
assert parsed == 256 and isinstance(parsed, int), f"parsed should be int 256, got {parsed!r}"
assert truncated == 3, f"int(3.9) truncates toward zero -> 3, got {truncated!r}"
print("numbers3 ok")
