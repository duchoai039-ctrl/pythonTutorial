# I AM NOT DONE

# A value that might be missing is typed with `| None` (Python 3.10+). This is
# Python's "Optional" — the value is either the given type or None.
#
#   middle_name: str | None = None
#   def find(name: str) -> str | None: ...
#
# TASK:
#   1. Annotate `nickname` as `str | None`, with the value None.
#   2. Define first_or_none(items) taking a list[int] and returning `int | None`
#      — the first item, or None when the list is empty.

# nickname: ... = None
# def first_or_none(items: list[int]) -> ...:
#     return items[0] if items else None


assert __annotations__["nickname"] == (str | None), "nickname should be str | None"
assert first_or_none.__annotations__["return"] == (int | None), "return should be int | None"
assert first_or_none([1, 2]) == 1
assert first_or_none([]) is None
print("hints4 ok")
