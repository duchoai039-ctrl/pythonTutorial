# Reference solution — balanced_brackets
def is_balanced(text: str) -> bool:
    pairs = {")": "(", "]": "[", "}": "{"}
    openers = set(pairs.values())
    stack = []
    for ch in text:
        if ch in openers:
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack


if __name__ == "__main__":
    assert is_balanced("") is True
    assert is_balanced("()") is True
    assert is_balanced("([]{})") is True
    assert is_balanced("(a[b]{c})") is True
    assert is_balanced("(]") is False
    assert is_balanced("([)]") is False
    assert is_balanced("(((") is False
    assert is_balanced(")(") is False
    print("balanced_brackets ok")
