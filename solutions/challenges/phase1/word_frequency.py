# Reference solution — word_frequency
def top_words(text: str, n: int) -> list[tuple[str, int]]:
    counts: dict[str, int] = {}
    for word in text.split():
        word = word.lower()
        counts[word] = counts.get(word, 0) + 1
    ordered = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))
    return ordered[:n]


if __name__ == "__main__":
    assert top_words("", 3) == []
    assert top_words("the cat the dog the bird cat", 2) == [("the", 3), ("cat", 2)]
    assert top_words("banana apple cherry", 2) == [("apple", 1), ("banana", 1)]
    assert top_words("a a a b b c", 3) == [("a", 3), ("b", 2), ("c", 1)]
    print("word_frequency ok")
