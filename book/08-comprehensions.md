# Chapter 8 — Comprehensions

Comprehensions are Python's most recognisable feature: a compact way to build
a list, dict, or set from an iterable. They're the loops of Chapter 4 applied
to the collections of Chapters 6–7, folded into a single expression. Once they
click, you'll write them constantly — the trick is knowing when *not* to.

Exercises for this chapter: `comp1` … `comp7`.

## The list comprehension

The shape is: **expression, then a `for`**.

```python
[expression for item in iterable]

squares = [n * n for n in range(5)]     # [0, 1, 4, 9, 16]
lengths = [len(w) for w in words]
```

It replaces the three-line "empty list, loop, append" ritual:

```python
# the long way
squares = []
for n in range(5):
    squares.append(n * n)

# the comprehension — same result
squares = [n * n for n in range(5)]
```

## Filtering with `if`

An `if` at the **end** keeps only the items that match:

```python
evens = [n for n in range(10) if n % 2 == 0]   # [0, 2, 4, 6, 8]
```

## Two different `if`s — don't confuse them

This is the one thing people trip on. The position of the `if` changes its
meaning entirely:

```python
# FILTER — drops items. `if` goes at the END:
positives = [n for n in nums if n > 0]

# TRANSFORM — keeps every item, changes each. This is a conditional
# EXPRESSION, and it goes at the FRONT (before the for):
clamped = [n if n > 0 else 0 for n in nums]
```

Rule of thumb: `... if cond` at the end = filter; `a if cond else b ...` at the
front = transform.

## Dict and set comprehensions

Same idea, different brackets:

```python
# dict — needs a key: value expression
{w: len(w) for w in words}          # {"hi": 2, "hey": 3}
{k: v for k, v in pairs}            # build from (key, value) pairs

# set — braces, single expression, unique results
{len(w) for w in words}             # distinct lengths
```

## Generator expressions

Swap the brackets for **parentheses** and you get a *generator expression*: it
produces items lazily, one at a time, without building the whole collection in
memory. Perfect fed straight into a consumer like `sum`, `max`, `any`, `all`:

```python
sum(n * n for n in range(1000))     # no 1000-element list is ever built
any(x < 0 for x in xs)              # stops at the first negative
all(x > 0 for x in xs)
```

`any()` is `True` if at least one item is truthy; `all()` if every item is.

## Multiple clauses (and flattening)

A comprehension can chain several `for`s, read left-to-right like nested loops.
The common case is flattening:

```python
flat = [x for row in matrix for x in row]
flat_evens = [x for row in matrix for x in row if x % 2 == 0]
```

## ⚠ When NOT to use one

Comprehensions are for **building a collection from an expression**. Reach for
a plain loop when:

- You're doing it for a **side effect** (printing, writing to a file, calling
  an API). `[print(x) for x in xs]` builds a junk list of `None`s — just write
  a `for` loop.
- The logic is getting **hard to read** — several clauses, nested conditionals.
  A comprehension you have to decode is worse than a clear loop.

Clarity wins. If a comprehension doesn't fit comfortably on a line or two, it
probably wants to be a loop.

---

That's the chapter. Back to the terminal — the watcher is on `comp1`.

Previous: **[Chapter 7 — Dicts & sets](07-dicts-sets.md)** ·
Next: **[Chapter 9 — Errors & exceptions](09-errors.md)**
