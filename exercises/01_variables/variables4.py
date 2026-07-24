# I AM NOT DONE

# Two everyday tools: augmented assignment (+=, -=, *=, ...) and unpacking
# a sequence into several names at once.
#
# TASK:
#   1. Use += to add 5 to `total`.
#   2. Unpack the list [3, 4] into the names `width` and `height`.

total = 10
# total += ...

# width, height = ...


assert total == 15, f"total should be 15, got {total}"
assert width == 3 and height == 4, f"got width={width}, height={height}"
print("variables4 ok")
