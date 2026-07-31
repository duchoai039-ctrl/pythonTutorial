# Reference solution — caesar_cipher
def encrypt(text: str, shift: int) -> str:
    result = []
    for ch in text:
        if "a" <= ch <= "z":
            result.append(chr((ord(ch) - ord("a") + shift) % 26 + ord("a")))
        elif "A" <= ch <= "Z":
            result.append(chr((ord(ch) - ord("A") + shift) % 26 + ord("A")))
        else:
            result.append(ch)
    return "".join(result)


if __name__ == "__main__":
    assert encrypt("abc", 1) == "bcd"
    assert encrypt("XYZ", 3) == "ABC"
    assert encrypt("Hello, World!", 3) == "Khoor, Zruog!"
    assert encrypt("abc", 0) == "abc"
    assert encrypt("bcd", -1) == "abc"
    assert encrypt("Zebra-493?", 1) == "Afcsb-493?"
    print("caesar_cipher ok")
