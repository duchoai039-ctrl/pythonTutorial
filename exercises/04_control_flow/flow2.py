# I AM NOT DONE

# The conditional expression (Python's ternary) puts the value FIRST:
#
#     result = a if condition else b
#
# Note the word order differs from the `condition ? a : b` you may know from
# other languages. Read it left to right: "a, if condition, otherwise b".
#
# TASK: given n = 7, use a ONE-LINE conditional expression to set `parity`
# to "even" when n is even, otherwise "odd".

n = 7
# parity = ...


assert parity == "odd", f'7 is odd, got {parity!r}'
print("flow2 ok")
