# I AM NOT DONE

# A Python oddity: loops can have an `else` clause. It runs ONLY if the loop
# finished WITHOUT hitting `break`. It's perfect for "search, else report":
#
#   for x in items:
#       if matches(x):
#           break
#   else:
#       # runs only if we never broke out -> nothing matched
#       ...
#
# TASK: scan `numbers` for the first value greater than 10. Set `found` to that
# value and `break`. If the loop completes with no match, the `else` clause
# should set `found` to -1.

numbers = [3, 7, 12, 5]
found = None
# for x in numbers:
#     if ...:
#         found = x
#         break
# else:
#     found = -1


assert found == 12, f"first value > 10 is 12, got {found}"
print("flow6 ok")
