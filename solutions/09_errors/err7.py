# Solution
def to_number(text):
    try:
        return int(text)
    except ValueError:
        return None


assert to_number("123") == 123, "valid integer text parses"
assert to_number("-5") == -5, "negative integers parse too"
assert to_number("abc") is None, "non-numeric text returns None"
assert to_number("3.5") is None, "int() rejects '3.5', so it returns None"
print("err7 ok")
