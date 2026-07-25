# Solution
scores: list[int] = [90, 80]


def totals(prices: dict[str, int]) -> int:
    return sum(prices.values())


assert __annotations__["scores"] == list[int], "scores should be list[int]"
assert totals.__annotations__ == {"prices": dict[str, int], "return": int}, f"got {totals.__annotations__}"
assert totals({"a": 2, "b": 3}) == 5
print("hints3 ok")
