# Solution
price = f"{3.5:.2f}"
padded = f"{7:03d}"

assert price == "3.50", f'price should be "3.50", got {price!r}'
assert padded == "007", f'padded should be "007", got {padded!r}'
print("strings5 ok")
