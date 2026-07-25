# Solution
nums = [1, 2, 3, 4, 5]
sum_squares = sum(n * n for n in nums)
any_negative = any(n < 0 for n in nums)

assert sum_squares == 55, f"1+4+9+16+25 = 55, got {sum_squares}"
assert any_negative is False, "none of the numbers are negative"
print("comp6 ok")
