# I AM NOT DONE

# A function that returns nothing is annotated `-> None`:
#
#   def log(msg: str) -> None:
#       ...
#
# (The annotation stored for `-> None` is literally the object None.)
#
# TASK: annotate log(message) so that `message` is a str and the return type is
# None. Its body should append message to the `messages` list.

messages = []
# def log(message: ...) -> ...:
#     messages.append(message)


log("hi")
assert log.__annotations__ == {"message": str, "return": None}, f"got {log.__annotations__}"
assert messages == ["hi"]
print("hints2 ok")
