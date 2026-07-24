# Chapter 2 — Numbers & booleans

Numbers look familiar coming from any language, but Python makes a few
choices that will bite you if you assume it works like C, Java, or JS. This
page is those choices.

Exercises for this chapter: `numbers1` … `numbers6`.

## `/` always gives a float

This is the big one. In many languages `7 / 2` is `3` because both operands
are integers. In Python, `/` is **true division** and always returns a float:

```python
7 / 2      # 3.5   (a float, always)
6 / 2      # 3.0   (still a float!)
```

When you want the integer result, use `//` — **floor division** — which
rounds toward negative infinity:

```python
7 // 2     # 3
-7 // 2    # -4   (floor, not truncation — note this for negatives)
```

## `%` is remainder, `**` is power — and `^` is a trap

```python
17 % 5     # 2      remainder
3 ** 3     # 27     exponentiation
```

`n % 2` is the idiomatic even/odd test. And beware: **`^` is not power**, it's
bitwise XOR. `3 ^ 3` is `0`, not `27`. If you came from a language where `^`
means "to the power of," this is a classic first bug.

## Integers never overflow

Python integers have unlimited precision. There is no `int64` ceiling to
crash into:

```python
2 ** 100   # 1267650600228229401496703205376, exactly
```

## Converting between types is explicit

```python
int("256")   # 256    parse a string
float("3.5") # 3.5
int(3.9)     # 3      truncates toward zero — it does NOT round
str(256)     # "256"
```

If you want rounding rather than truncation, use `round(3.9)` → `4`.

## Truthiness: what counts as false

Anywhere a boolean is expected (`if`, `while`, `and`, `or`), Python asks "is
this truthy?" The **falsy** values are a short list:

- `0`, `0.0`
- `""` (empty string)
- `[]`, `{}`, `()`, `set()` (empty containers)
- `None`

**Everything else is truthy.** So you write `if items:` instead of
`if len(items) > 0:`. `bool(x)` gives you the answer explicitly.

## Booleans are integers

`bool` is a subclass of `int`, so:

```python
True == 1      # True
False == 0     # True
True + True    # 2   (occasionally handy for counting)
```

## `and` / `or` return an operand, not a bool

Another surprise: these operators **short-circuit** and return one of the
original values, not `True`/`False`:

```python
x or y     # x if x is truthy, else y
x and y    # x if x is falsy,  else y
```

That's why `or` is the idiomatic "default when empty":

```python
name = ""
display = name or "Anonymous"   # "Anonymous"
```

And a chain returns the first truthy value (or the last one if none are):

```python
0 or "" or "found" or "later"   # "found"
```

## Chained comparisons

Python lets you write comparisons the way maths does. This is unusual — most
languages don't allow it — but it's clean and idiomatic here:

```python
0 < x < 100        # means (0 < x) and (x < 100)
low <= v <= high   # range check, no `and` needed
```

---

That's the chapter. Back to the terminal — the watcher is on `numbers1`.

Previous: **[Chapter 1 — Variables](01-variables.md)** ·
Next: **[Chapter 3 — Strings](03-strings.md)**
