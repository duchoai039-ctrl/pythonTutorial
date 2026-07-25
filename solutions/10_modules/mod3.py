# Solution
from greetings import greet, GREETING

msg = greet("Ada")
g = GREETING

assert msg == "Hello, Ada!", f"got {msg!r}"
assert g == "Hello", f"got {g!r}"
print("mod3 ok")
