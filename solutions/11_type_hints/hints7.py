# Solution
def summarize(scores: list[int]) -> dict[str, int]:
    return {"count": len(scores), "total": sum(scores), "max": max(scores)}


assert summarize.__annotations__ == {"scores": list[int], "return": dict[str, int]}, f"got {summarize.__annotations__}"
assert summarize([3, 1, 2]) == {"count": 3, "total": 6, "max": 3}
print("hints7 ok")
