# Solution
csv = "red,green,blue"
parts = csv.split(",")
joined = " | ".join(parts)

assert parts == ["red", "green", "blue"], f"parts should be the 3 colours, got {parts!r}"
assert joined == "red | green | blue", f'joined should be "red | green | blue", got {joined!r}'
print("strings4 ok")
