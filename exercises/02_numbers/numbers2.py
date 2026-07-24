# I AM NOT DONE

# `%` is the remainder (modulo). `**` is exponentiation.
#
# Watch out: `**` is power, NOT `^`. In Python `^` is bitwise XOR, so `3 ^ 3`
# is 0, not 27 — a favourite bug for people arriving from other languages.
#
# A everyday use of `%`: test even/odd with `n % 2`.
#
# TASK:
#   1. Set `remainder` to 17 modulo 5.
#   2. Set `cube` to 3 raised to the power 3 (using **).
#   3. Set `is_even` to whether 42 is even, using the % operator.

# remainder = ...
# cube = ...
# is_even = ...


assert remainder == 2, f"remainder should be 2, got {remainder!r}"
assert cube == 27, f"cube should be 27, got {cube!r}"
assert is_even is True, "is_even should be True (42 is even)"
print("numbers2 ok")
