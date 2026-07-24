# Solution — the None-default idiom avoids the shared-mutable-default bug.
def append_to(item, target=None):
    if target is None:
        target = []
    target.append(item)
    return target


first = append_to(1)
second = append_to(2)

assert first == [1], f"first should be [1], got {first}"
assert second == [2], f"each call should start fresh; got {second}"
print("func4 ok")
