# CHALLENGE — word_frequency
#
# No scaffolding on purpose. Read the problem, pick your approach, make the
# tests pass.  python word_frequency.py
#
# Think about: counting is easy (you did it in the dicts chapter). The tricky
# part is the ORDER: most frequent first, but ties broken alphabetically. How do
# you sort by two things at once? (Chapter 13's key= is your friend.)

def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """Return the `n` most common words in `text` as (word, count) tuples.
    Words are lowercased and split on whitespace. Sort by count descending; break
    ties alphabetically by the word.

    Example: top_words("the cat the dog the", 2) -> [("the", 3), ("cat", 1)]
    """
    raise NotImplementedError


if __name__ == "__main__":
    assert top_words("", 3) == []
    assert top_words("the cat the dog the bird cat", 2) == [("the", 3), ("cat", 2)]
    # all tied on count -> pure alphabetical, and n limits the result
    assert top_words("banana apple cherry", 2) == [("apple", 1), ("banana", 1)]
    assert top_words("a a a b b c", 3) == [("a", 3), ("b", 2), ("c", 1)]
    print("word_frequency ok")
