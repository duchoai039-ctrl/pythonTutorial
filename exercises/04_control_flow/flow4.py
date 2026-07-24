# I AM NOT DONE

# `while` repeats as long as a condition holds (there is no do-while).
# `break` leaves the loop immediately; `continue` skips to the next iteration.
#
# TASK:
#   1. With a WHILE loop, count how many times you can halve `n` with integer
#      division (n //= 2) before it reaches 0. Store the count in `steps`.
#   2. With a FOR loop over range(1, 11) and `continue`, sum only the ODD
#      numbers into `odd_sum`.

n = 8
steps = 0
# while n > 0:
#     ...

odd_sum = 0
# for i in range(1, 11):
#     if ...:
#         continue
#     ...


assert steps == 4, f"8 -> 4 -> 2 -> 1 -> 0 is 4 steps, got {steps}"
assert odd_sum == 25, f"1+3+5+7+9 = 25, got {odd_sum}"
print("flow4 ok")
