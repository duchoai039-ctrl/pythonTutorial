# I AM NOT DONE

# Bind the exception object with `as` to inspect it — str(err) gives its
# message.
#
#   try:
#       ...
#   except ZeroDivisionError as err:
#       message = str(err)
#
# TASK: given a = 10 and b = 0, dividing raises ZeroDivisionError.
#   1. In a try, attempt result = a / b.
#   2. In the except, set `result` to None and set `msg` to str(err).

a = 10
b = 0
result = "unset"
msg = ""
# try:
#     result = a / b
# except ZeroDivisionError as err:
#     ...


assert result is None, f"result should be None after the error, got {result!r}"
assert "division by zero" in msg, f"msg should contain the error text, got {msg!r}"
print("err2 ok")
