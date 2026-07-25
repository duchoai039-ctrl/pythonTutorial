# Chapter 7 — Dicts & sets

Two more collections, both built on hashing. A **dict** maps keys to values
(hash map / object / associative array, depending on your background). A
**set** is an unordered collection of unique items. If you know maps and sets
from another language, this is mostly about Python's spelling and a couple of
sharp edges.

Exercises for this chapter: `dicts1` … `dicts5`, then `sets1`, `sets2`.

## Dicts: keys to values

```python
ages = {"ada": 36, "bob": 40}
ages["ada"]          # 36        lookup
ages["cara"] = 25    # add / update
"bob" in ages        # True      membership tests KEYS
```

Keys must be **hashable** — strings, numbers, and tuples work; lists don't
(they're mutable). Values can be anything.

### `[]` raises, `.get()` doesn't

Looking up a missing key with `d[key]` raises `KeyError`. When you'd rather
have a fallback, use `.get()`:

```python
stock = {"apples": 5}
stock["pears"]           # KeyError!
stock.get("pears")       # None
stock.get("pears", 0)    # 0     supply your own default
```

### Iteration yields keys

Iterating a dict gives you its **keys**. Ask explicitly for the rest:

```python
for k in prices:            ...   # keys
for v in prices.values():   ...   # values
for k, v in prices.items(): ...   # pairs
```

Since Python 3.7, dicts preserve **insertion order**, so all of these come out
in the order you added the entries — unlike hash maps in many other languages.

### The counting idiom

Tallying occurrences comes up constantly. The `.get`-with-default pattern:

```python
counts = {}
for ch in "banana":
    counts[ch] = counts.get(ch, 0) + 1
# {"b": 1, "a": 3, "n": 2}
```

(`collections.Counter` does exactly this for you — but know the pattern.)

### Merging and removing

```python
d.update(other)   # merge other in, overwriting on conflicts
d.pop(key)        # remove key and RETURN its value
del d[key]        # remove key, no return
```

## Sets: unique, unordered

```python
s = {1, 2, 3}
empty = set()        # ⚠ {} is an empty DICT, not a set
```

The single most useful trick: **deduplicate** by constructing a set from a
sequence.

```python
set([1, 2, 2, 3, 3, 3])   # {1, 2, 3}
```

Membership (`x in s`) is fast — this is why sets are the right tool for
"have I seen this before?" checks.

### Set algebra

```python
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

a | b   # {1, 2, 3, 4, 5, 6}   union (in either)
a & b   # {3, 4}              intersection (in both)
a - b   # {1, 2}              difference (in a, not b)
a ^ b   # {1, 2, 5, 6}        symmetric difference (in exactly one)
```

Add and remove with `s.add(x)`, `s.remove(x)` (errors if missing), or
`s.discard(x)` (silent if missing).

## When to reach for which

- **dict** — you need to look values up by a key.
- **set** — you need uniqueness or fast membership, and don't care about order.
- **list** — you need order and/or duplicates (Chapter 6).
- **tuple** — a fixed record, or a hashable key for a dict/set.

---

That's the chapter. Back to the terminal — the watcher is on `dicts1`.

Previous: **[Chapter 6 — Lists & tuples](06-lists.md)** ·
Next: **[Chapter 8 — Comprehensions](08-comprehensions.md)**
