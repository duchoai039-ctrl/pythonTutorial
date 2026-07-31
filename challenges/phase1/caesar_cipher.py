# CHALLENGE — caesar_cipher
#
# Harder than a drill, smaller than a project. There's no step-by-step here:
# read the problem, decide your own approach, and make the tests at the bottom
# pass. Run it with:  python caesar_cipher.py
#
# Think about: how do you "wrap" from z back to a? (Hint to yourself: there's a
# reason Chapter 2 taught you the % operator.) How do you leave non-letters and
# case alone?

def encrypt(text: str, shift: int) -> str:
    """Shift every ASCII letter in `text` forward by `shift` positions, wrapping
    within its own case (z -> a, Z -> A). Non-letters are left unchanged, and a
    letter's case is preserved. `shift` may be negative.

    Example: encrypt("abc", 1) -> "bcd";  encrypt("XYZ", 3) -> "ABC"
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert encrypt("abc", 1) == "bcd"
    assert encrypt("XYZ", 3) == "ABC"
    assert encrypt("Hello, World!", 3) == "Khoor, Zruog!"
    assert encrypt("abc", 0) == "abc"
    assert encrypt("bcd", -1) == "abc"
    assert encrypt("Zebra-493?", 1) == "Afcsb-493?"
    print("caesar_cipher ok")
