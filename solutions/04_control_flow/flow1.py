# Solution
score = 72
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

assert grade == "C", f'grade for 72 should be "C", got {grade!r}'
print("flow1 ok")
