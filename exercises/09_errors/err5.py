# I AM NOT DONE

# The full shape has four clauses:
#   try:     the risky code
#   except:  runs only if a matching error occurred
#   else:    runs only if NO error occurred
#   finally: ALWAYS runs (cleanup), error or not
#
# TASK: complete the block so `log` records the order things run in. Inside the
# try, append "try" and then `raise ValueError("boom")`. Fill the except, else,
# and finally to append their own names.
#
# Because an error IS raised here, `else` is skipped but `finally` still runs.

log = []
# try:
#     log.append("try")
#     raise ValueError("boom")
# except ValueError:
#     ...
# else:
#     ...
# finally:
#     ...


assert log == ["try", "except", "finally"], f"got {log}"
print("err5 ok")
