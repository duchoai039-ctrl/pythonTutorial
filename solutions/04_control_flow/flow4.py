# Solution
n = 8
steps = 0
while n > 0:
    n //= 2
    steps += 1

odd_sum = 0
for i in range(1, 11):
    if i % 2 == 0:
        continue
    odd_sum += i

assert steps == 4, f"8 -> 4 -> 2 -> 1 -> 0 is 4 steps, got {steps}"
assert odd_sum == 25, f"1+3+5+7+9 = 25, got {odd_sum}"
print("flow4 ok")
