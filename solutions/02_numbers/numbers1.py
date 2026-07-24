# Solution
exact = 7 / 2
whole = 7 // 2

assert exact == 3.5, f"exact should be 3.5, got {exact!r}"
assert isinstance(exact, float), "exact should be a float"
assert whole == 3, f"whole should be 3, got {whole!r}"
assert isinstance(whole, int), "whole should be an int"
print("numbers1 ok")
