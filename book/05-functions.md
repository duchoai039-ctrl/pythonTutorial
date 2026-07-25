# Chapter 5 — Functions

Functions are the last big fundamentals topic before we get into collections.
The basics will feel familiar; the interesting parts are Python's argument
handling (defaults, keyword args, `*args`/`**kwargs`), tuple returns, and one
famous trap.

Exercises for this chapter: `func1` … `func7`.

## Defining and returning

`def`, a colon, an indented body. No braces, no declared return type:

```python
def add(a, b):
    return a + b
```

A function stops and hands back a value at `return`. If it reaches the end
**without** a `return`, it returns `None`. Functions written for side effects
(printing, appending to something) simply don't return anything:

```python
def remember(item):
    history.append(item)     # no return -> the call evaluates to None
```

### Docstrings

A string as the first line of the body documents the function; tools and
`help()` read it:

```python
def area(w, h):
    """Return the area of a w x h rectangle."""
    return w * h
```

## Default and keyword arguments

Parameters can have defaults, which makes them optional. Callers can also pass
arguments **by name**, in any order:

```python
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

greet("Ada")                 # "Hello, Ada!"
greet("Ada", "Hi")           # "Hi, Ada!"     positional
greet("Ada", greeting="Hey") # "Hey, Ada!"    keyword
```

Keyword arguments are used *constantly* in Python — libraries like FastAPI
lean on them heavily, so get comfortable now.

## ⚠ The mutable default argument trap

This one bites everyone once. A default value is evaluated **once, when the
function is defined** — not on each call. So a mutable default is shared
across all calls:

```python
def append_to(item, target=[]):   # BUG: the [] is created once
    target.append(item)
    return target

append_to(1)   # [1]
append_to(2)   # [1, 2]  ← the list persisted!
```

The fix is the **None-default idiom**: default to `None`, and build a fresh
object inside:

```python
def append_to(item, target=None):
    if target is None:
        target = []
    target.append(item)
    return target
```

Rule of thumb: never use a mutable default (`[]`, `{}`, `set()`). Use `None`.

## Returning multiple values

Return a tuple and let the caller unpack it — no "out parameters" needed:

```python
def stats(nums):
    return min(nums), max(nums)

lo, hi = stats([3, 1, 2])
```

## `*args` and `**kwargs`

To accept any number of arguments:

```python
def total(*nums):        # nums is a tuple of the positional args
    return sum(nums)

def tag(**attrs):        # attrs is a dict of the keyword args
    return attrs

total(1, 2, 3)           # 6
tag(id="x", cls="y")     # {"id": "x", "cls": "y"}
```

The names `args` and `kwargs` are convention; the `*` and `**` are what
matter. You'll also see `*`/`**` used at the *call* site to unpack a
list/dict into arguments — we'll meet that again later.

## Scope: local by default

A name assigned inside a function is **local**. A function can freely *read*
names from the enclosing module scope, but to *rebind* a global it must say
so with `global`:

```python
multiplier = 3

def scale(x):
    return x * multiplier      # reading the global is fine

counter = 0
def bump():
    global counter             # needed to REBIND a global
    counter += 1
```

Needing `global` is usually a hint that returning a value would be cleaner.
Prefer functions that take inputs and return outputs over ones that reach out
and mutate module state.

---

That's the end of the fundamentals loop. From here the roadmap moves into
collections (lists, tuples, dicts, sets). Back to the terminal — the watcher
is on `func1`.

Previous: **[Chapter 4 — Control flow](04-control-flow.md)** ·
Next: **[Chapter 6 — Lists & tuples](06-lists.md)**
