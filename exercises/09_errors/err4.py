# I AM NOT DONE

# `raise` throws an exception yourself. Raise a built-in type with a message:
#
#   raise ValueError("must be positive")
#
# TASK: define set_age(age) that:
#   * returns age when age >= 0, but
#   * raises ValueError("age must be non-negative") when age < 0.

# def set_age(age):
#     ...


assert set_age(30) == 30, "a valid age should be returned"

# This block checks that a negative age raises (it also shows try/except again):
try:
    set_age(-5)
    raised = False
except ValueError:
    raised = True

assert raised is True, "set_age(-5) should raise ValueError"
print("err4 ok")
