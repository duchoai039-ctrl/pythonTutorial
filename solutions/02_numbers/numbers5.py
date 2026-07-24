# Solution
name = ""
display = name or "Anonymous"
first_truthy = 0 or "" or "found" or "later"

assert display == "Anonymous", f'expected "Anonymous", got {display!r}'
assert first_truthy == "found", f"`or` returns the first truthy operand, got {first_truthy!r}"
print("numbers5 ok")
