# Solution
def set_age(age):
    if age < 0:
        raise ValueError("age must be non-negative")
    return age


assert set_age(30) == 30, "a valid age should be returned"

try:
    set_age(-5)
    raised = False
except ValueError:
    raised = True

assert raised is True, "set_age(-5) should raise ValueError"
print("err4 ok")
