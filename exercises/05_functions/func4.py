# I AM NOT DONE

# A CLASSIC Python trap. A default argument is evaluated ONCE, when the
# function is defined — NOT on each call. So a mutable default like [] is
# shared across every call and keeps accumulating.
#
# The function below has exactly that bug: the second call sees the list left
# over from the first. Fix it with the None-default idiom — default to None,
# and create a fresh list inside the function when target is None — so every
# call with no target starts empty.

def append_to(item, target=[]):
    target.append(item)
    return target


first = append_to(1)
second = append_to(2)

assert first == [1], f"first should be [1], got {first}"
assert second == [2], f"each call should start fresh; got {second}"
print("func4 ok")
