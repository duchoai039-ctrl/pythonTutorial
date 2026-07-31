# Reference solution — flatten (recursion)
def flatten(items: list) -> list:
    result = []
    for x in items:
        if isinstance(x, list):
            result.extend(flatten(x))
        else:
            result.append(x)
    return result


if __name__ == "__main__":
    assert flatten([]) == []
    assert flatten([1, 2, 3]) == [1, 2, 3]
    assert flatten([1, [2, [3, 4]], 5]) == [1, 2, 3, 4, 5]
    assert flatten([[[[1]]], 2]) == [1, 2]
    assert flatten([1, [], [2, []], 3]) == [1, 2, 3]
    print("flatten ok")
