# Solution
numbers = [3, 7, 12, 5]
found = None
for x in numbers:
    if x > 10:
        found = x
        break
else:
    found = -1

assert found == 12, f"first value > 10 is 12, got {found}"
print("flow6 ok")
