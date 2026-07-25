# Chapter 11 — Type hints

If you came from a typed language, you've probably missed being able to say
"this is an `int`." Python lets you — with **type hints**. The twist: they're
**optional and not enforced at runtime**. Python won't stop you assigning the
"wrong" type. Hints exist for *humans*, *editors*, *type checkers* like mypy,
and — crucially for where this course is going — *libraries like FastAPI*, which
read your hints to validate requests and generate docs.

This chapter is here (rather than buried later) precisely because FastAPI is
built on type hints. Get comfortable now.

Exercises for this chapter: `hints1` … `hints7`.

## Annotating variables and functions

```python
count: int = 0

def greet(name: str) -> str:
    return f"Hello, {name}!"
```

The part after `->` is the return type. Annotations are just data — Python
stashes them in `__annotations__`:

```python
greet.__annotations__     # {'name': str, 'return': str}
```

That's literally how tools (and this chapter's checks) read them.

## `-> None`

A function that returns nothing is annotated `-> None`:

```python
def log(message: str) -> None:
    print(message)
```

## Describing what's inside a container

Use the built-in generics (Python 3.9+) to say what a container holds:

```python
scores: list[int] = [90, 80]
prices: dict[str, int] = {"pen": 2}
point: tuple[int, int] = (3, 4)
tags: set[str] = {"a", "b"}

def totals(prices: dict[str, int]) -> int:
    return sum(prices.values())
```

## Optional values: `| None`

A value that might be absent is `X | None` (Python 3.10+) — Python's "Optional":

```python
nickname: str | None = None

def first_or_none(items: list[int]) -> int | None:
    return items[0] if items else None
```

You can union any types this way: `int | str`, `float | None`, etc.

## ⚠ Hints are NOT enforced at runtime

This is the thing to burn in. A hint is a *promise*, not a *check*:

```python
def shout(text: str) -> int:
    return text.upper()      # returns a str — Python does not care

shout("hi")                  # runs fine, returns "HI"
```

Python runs this happily. Only a **type checker** (mypy, Pyright, your editor's
inline checks) would flag the mismatch. If you want runtime *validation* of
types, that's a job for a library — which is exactly what Pydantic/FastAPI do,
using these same annotations.

## Annotations that do work: dataclasses

Some tools *act* on your annotations. `@dataclass` reads the annotated class
fields and generates `__init__`, `__repr__`, `__eq__`, and more for you:

```python
from dataclasses import dataclass

@dataclass
class User:
    name: str
    age: int

u = User("Ada", 36)          # __init__ generated from the fields
User("Ada", 36) == User("Ada", 36)   # True — __eq__ generated too
```

This is a direct preview of **Pydantic models**, FastAPI's request/response
types, which look almost identical but *also validate and convert* the data.

## How much should you annotate?

Convention, not law:

- **Do** annotate function signatures (params and return) — that's where hints
  pay off most, and what FastAPI needs.
- **Often skip** obvious local variables — `n = 0` doesn't need `n: int = 0`.
- Reach for a type checker (mypy or your editor) to actually *use* the hints;
  otherwise they're just documentation.

---

That's type hints. Next we put dicts and lists to real-world work with nested
data and JSON. Back to the terminal — the watcher is on `hints1`.

Previous: **[Chapter 10 — Modules & imports](10-modules.md)** ·
Next: **[Chapter 12 — Nested data & JSON](12-nested-json.md)**
