# Solution
a = [1, 2, 3]
b = [4, 5]
joined = [*a, *b]
framed = [0, *a, 99]

assert joined == [1, 2, 3, 4, 5], f"got {joined}"
assert framed == [0, 1, 2, 3, 99], f"got {framed}"
print("idiom5 ok")
