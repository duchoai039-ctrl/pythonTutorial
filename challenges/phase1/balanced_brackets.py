# CHALLENGE — balanced_brackets
#
# No scaffolding on purpose. Read the problem, pick your approach, make the
# tests pass.  python balanced_brackets.py
#
# Think about: why isn't "count the open and close brackets" enough? What data
# structure lets you check that the MOST RECENT opener is the one being closed?

def is_balanced(text: str) -> bool:
    """Return True if every (), [] and {} in `text` is opened and closed in the
    correct order, and False otherwise. Any other characters are ignored.

    Example: is_balanced("(a[b]{c})") -> True;  is_balanced("([)]") -> False
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([]{})") is True
    assert is_balanced("(a[b]{c})") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False       # correct count, wrong order
    assert is_balanced("(((") is False
    assert is_balanced(")(") is False
    print("balanced_brackets ok")
