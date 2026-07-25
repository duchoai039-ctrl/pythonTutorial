# I AM NOT DONE

# Python favours EAFP — "Easier to Ask Forgiveness than Permission." Rather
# than checking every precondition first (LBYL, "Look Before You Leap"), you
# just try the operation and handle the exception if it fails. It's often
# cleaner and avoids gaps between the check and the action.
#
# TASK: define to_number(text) that returns int(text), or returns None if text
# isn't a valid integer — using try/except, NOT manual character checks.
#   to_number("123") -> 123,  to_number("abc") -> None,  to_number("3.5") -> None

# def to_number(text):
#     ...


assert to_number("123") == 123, "valid integer text parses"
assert to_number("-5") == -5, "negative integers parse too"
assert to_number("abc") is None, "non-numeric text returns None"
assert to_number("3.5") is None, "int() rejects '3.5', so it returns None"
print("err7 ok")
