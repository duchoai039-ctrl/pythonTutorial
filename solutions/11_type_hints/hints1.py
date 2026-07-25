# Solution
title: str = "Book"


def add(a: int, b: int) -> int:
    return a + b


assert __annotations__["title"] is str, "title should be annotated as str"
assert add.__annotations__ == {"a": int, "b": int, "return": int}, f"got {add.__annotations__}"
assert add(2, 3) == 5
print("hints1 ok")
