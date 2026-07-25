# Solution
scores = [90, 80, 70, 60]
top, *others = scores
lead, *middle, last = scores

assert top == 90 and others == [80, 70, 60], f"got top={top!r}, others={others!r}"
assert lead == 90 and middle == [80, 70] and last == 60, f"got lead={lead!r}, middle={middle!r}, last={last!r}"
print("lists6 ok")
