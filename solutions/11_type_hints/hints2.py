# Solution
messages = []


def log(message: str) -> None:
    messages.append(message)


log("hi")
assert log.__annotations__ == {"message": str, "return": None}, f"got {log.__annotations__}"
assert messages == ["hi"]
print("hints2 ok")
