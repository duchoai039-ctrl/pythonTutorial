# I AM NOT DONE

# Put it together — annotate a whole function with a container return type.
#
# TASK: define summarize(scores) that takes a list[int] and returns a
# dict[str, int] with three keys: "count", "total", and "max".
#   summarize([3, 1, 2]) -> {"count": 3, "total": 6, "max": 3}

# def summarize(scores: list[int]) -> dict[str, int]:
#     return {"count": ..., "total": ..., "max": ...}


assert summarize.__annotations__ == {"scores": list[int], "return": dict[str, int]}, f"got {summarize.__annotations__}"
assert summarize([3, 1, 2]) == {"count": 3, "total": 6, "max": 3}
print("hints7 ok")
