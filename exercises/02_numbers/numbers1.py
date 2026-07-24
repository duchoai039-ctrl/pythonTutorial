# I AM NOT DONE

# The classic cross-language trap: in many languages dividing two integers
# gives an integer. Not in Python.
#
#   /   is ALWAYS true division and returns a float:   7 / 2  -> 3.5
#   //  is floor division, rounding toward -infinity:  7 // 2 -> 3
#
# TASK:
#   1. Set `exact` to 7 divided by 2 using true division   (-> 3.5, a float).
#   2. Set `whole` to 7 divided by 2 using floor division   (-> 3, an int).

# exact = ...
# whole = ...


assert exact == 3.5, f"exact should be 3.5, got {exact!r}"
assert isinstance(exact, float), "exact should be a float"
assert whole == 3, f"whole should be 3, got {whole!r}"
assert isinstance(whole, int), "whole should be an int"
print("numbers1 ok")
