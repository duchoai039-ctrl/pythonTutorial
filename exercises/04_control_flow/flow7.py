# I AM NOT DONE

# `match` (Python 3.10+) is structural pattern matching — think of a switch,
# but more capable. Each branch is a `case`, and `case _` is the catch-all
# default. There is no fall-through between cases.
#
#   match command:
#       case "start":
#           ...
#       case _:
#           ...
#
# TASK: given command = "stop", use a `match` statement to set `action`:
#   "start" -> "running",  "stop" -> "halted",  anything else -> "unknown".

command = "stop"
# match command:
#     case ...


assert action == "halted", f'"stop" should map to "halted", got {action!r}'
print("flow7 ok")
