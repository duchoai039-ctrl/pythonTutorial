# I AM NOT DONE

# f-strings can FORMAT, not just interpolate. After a colon inside the braces
# you give a format spec:
#
#   f"{x:.2f}"    x as a float with exactly 2 decimal places
#   f"{n:03d}"    integer padded with leading zeros to width 3
#   f"{s:>8}"     right-align s in a field 8 characters wide
#
# TASK:
#   1. Set `price` to the number 3.5 formatted as a string with 2 decimals.
#   2. Set `padded` to the integer 7 formatted with leading zeros, width 3.

# price = ...
# padded = ...


assert price == "3.50", f'price should be "3.50", got {price!r}'
assert padded == "007", f'padded should be "007", got {padded!r}'
print("strings5 ok")
