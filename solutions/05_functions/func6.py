# Solution
def total(*nums):
    return sum(nums)


def count_kwargs(**attrs):
    return len(attrs)


assert total() == 0, "sum of no arguments is 0"
assert total(1, 2, 3) == 6, "sum of 1, 2, 3 is 6"
assert count_kwargs(id="x", cls="y") == 2, "two keyword args were passed"
print("func6 ok")
