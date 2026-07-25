# Solution
nickname: str | None = None


def first_or_none(items: list[int]) -> int | None:
    return items[0] if items else None


assert __annotations__["nickname"] == (str | None), "nickname should be str | None"
assert first_or_none.__annotations__["return"] == (int | None), "return should be int | None"
assert first_or_none([1, 2]) == 1
assert first_or_none([]) is None
print("hints4 ok")
