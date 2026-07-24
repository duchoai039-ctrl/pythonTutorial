# Solution
total = 0
for i in range(1, 101):
    total += i

evens = []
for i in range(0, 11, 2):
    evens.append(i)

assert total == 5050, f"sum of 1..100 is 5050, got {total}"
assert evens == [0, 2, 4, 6, 8, 10], f"got {evens}"
print("flow3 ok")
