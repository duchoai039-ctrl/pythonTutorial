# Solution
command = "stop"
match command:
    case "start":
        action = "running"
    case "stop":
        action = "halted"
    case _:
        action = "unknown"

assert action == "halted", f'"stop" should map to "halted", got {action!r}'
print("flow7 ok")
