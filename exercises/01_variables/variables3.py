# I AM NOT DONE

# Python can assign several names at once, and swap two names with no
# temporary variable. The right-hand side is packed into a tuple and then
# unpacked into the names on the left.
#
# TASK:
#   1. On ONE line, assign a = 1 and b = 2 using multiple assignment.
#   2. Then swap them (using the tuple-swap idiom) so that a == 2, b == 1.

# a, b = ...

# swap here:


assert (a, b) == (2, 1), f"expected (2, 1), got {(a, b)}"
print("variables3 ok")
