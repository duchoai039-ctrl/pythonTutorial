# Solution
a = 10
b = 0
result = "unset"
msg = ""
try:
    result = a / b
except ZeroDivisionError as err:
    result = None
    msg = str(err)

assert result is None, f"result should be None after the error, got {result!r}"
assert "division by zero" in msg, f"msg should contain the error text, got {msg!r}"
print("err2 ok")
