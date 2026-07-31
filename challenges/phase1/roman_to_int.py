# CHALLENGE — roman_to_int
#
# No scaffolding on purpose. Read the problem, pick your approach, make the
# tests pass.  python roman_to_int.py
#
# Think about: most symbols add up, but a few SUBTRACT (IV = 4, IX = 9, CM =
# 900). What's the rule that distinguishes them, and how do you spot it while
# scanning left to right?

VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}


def roman_to_int(s: str) -> int:
    """Convert an uppercase Roman numeral string to its integer value. When a
    smaller-value symbol appears immediately before a larger one, it is
    subtracted rather than added.

    Example: roman_to_int("IV") -> 4;  roman_to_int("MCMXCIV") -> 1994
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert roman_to_int("I") == 1
    assert roman_to_int("III") == 3
    assert roman_to_int("IV") == 4
    assert roman_to_int("IX") == 9
    assert roman_to_int("LVIII") == 58
    assert roman_to_int("XC") == 90
    assert roman_to_int("MCMXCIV") == 1994
    print("roman_to_int ok")
