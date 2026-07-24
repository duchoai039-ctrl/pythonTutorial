# Solution
greeting = "hello"
shout = greeting.upper()
swapped = greeting.replace("l", "L")

assert shout == "HELLO", f'shout should be "HELLO", got {shout!r}'
assert swapped == "heLLo", f'swapped should be "heLLo", got {swapped!r}'
assert greeting == "hello", "the original string must be unchanged"
print("strings2 ok")
