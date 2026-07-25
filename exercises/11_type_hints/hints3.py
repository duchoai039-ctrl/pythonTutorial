# I AM NOT DONE

# To describe what's INSIDE a container, use the built-in generics (Python 3.9+):
#
#   list[int]           a list of ints
#   dict[str, int]      a dict from str keys to int values
#   tuple[int, int]     a 2-tuple of ints
#   set[str]            a set of strings
#
# TASK:
#   1. Annotate `scores` as list[int], with the value [90, 80].
#   2. Define totals(prices) where `prices` is dict[str, int] and the return
#      type is int; it returns the sum of the values.

# scores: ... = [90, 80]
# def totals(prices: ...) -> int:
#     return sum(prices.values())


assert __annotations__["scores"] == list[int], "scores should be list[int]"
assert totals.__annotations__ == {"prices": dict[str, int], "return": int}, f"got {totals.__annotations__}"
assert totals({"a": 2, "b": 3}) == 5
print("hints3 ok")
