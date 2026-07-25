# Solution
log = []
try:
    log.append("try")
    raise ValueError("boom")
except ValueError:
    log.append("except")
else:
    log.append("else")
finally:
    log.append("finally")

assert log == ["try", "except", "finally"], f"got {log}"
print("err5 ok")
