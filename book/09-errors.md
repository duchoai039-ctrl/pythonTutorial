# Chapter 9 — Errors & exceptions

When something goes wrong, Python raises an **exception** — an object that
travels up the call stack until something catches it, or the program stops.
You've triggered plenty already (`KeyError`, `ValueError`, `ZeroDivisionError`).
This chapter is about catching them, raising your own, and the Pythonic mindset
around them.

Exercises for this chapter: `err1` … `err7`.

## try / except

Wrap risky code in `try`; handle failure in `except`. Always catch a
**specific** type — a bare `except:` hides bugs by swallowing everything.

```python
try:
    x = int(text)
except ValueError:
    x = 0
```

Some exceptions you'll meet often:

| Exception | Raised when |
| --- | --- |
| `ValueError` | right type, wrong value — `int("oops")` |
| `TypeError` | wrong type — `"a" + 1` |
| `KeyError` | missing dict key — `d["nope"]` |
| `IndexError` | list index out of range — `xs[99]` |
| `ZeroDivisionError` | `x / 0` |
| `FileNotFoundError` | opening a file that isn't there |

## Inspecting the exception

Bind it with `as` to read its message or attributes:

```python
try:
    result = a / b
except ZeroDivisionError as err:
    print(str(err))     # "division by zero"
```

## Catching several types

Give a tuple to handle multiple types in one clause, or stack several
`except` clauses to handle them differently:

```python
try:
    value = data["items"][5]
except (KeyError, IndexError):
    value = "missing"
```

Order matters when stacking: put more specific exceptions before more general
ones (a subclass before its parent).

## Raising

Throw an exception yourself with `raise`, usually with a helpful message:

```python
def set_age(age):
    if age < 0:
        raise ValueError("age must be non-negative")
    return age
```

Inside an `except`, a bare `raise` re-raises the current exception unchanged —
handy for logging and then letting it propagate.

## else and finally

The full shape has four parts:

```python
try:
    risky()
except SomeError:
    ...        # runs only if that error occurred
else:
    ...        # runs only if NO error occurred
finally:
    ...        # ALWAYS runs — cleanup, whether or not there was an error
```

`else` holds the "success" code that should *not* be inside the `try` (so you
don't accidentally catch exceptions from it). `finally` is for cleanup that
must happen no matter what — though for files and locks, the `with` statement
(a later chapter) usually does this for you.

## Custom exceptions

Define your own by subclassing `Exception`. The body is typically just `pass` —
the name is the message:

```python
class InsufficientFunds(Exception):
    pass

raise InsufficientFunds("balance too low")
```

Custom types let callers catch *your* specific error without accidentally
catching unrelated ones.

## The Pythonic mindset: EAFP

Many languages lean on **LBYL** — "Look Before You Leap" — checking every
precondition first. Python tends to prefer **EAFP** — "Easier to Ask
Forgiveness than Permission": just attempt the operation and handle the
exception if it fails.

```python
# LBYL
if key in d and isinstance(d[key], int):
    use(d[key])

# EAFP — often cleaner, and no gap between checking and acting
try:
    use(d[key])
except (KeyError, TypeError):
    ...
```

Neither is always right, but when you see a pile of defensive `if` checks
around an operation, a `try`/`except` is often the more Pythonic shape.

---

That's the end of Phase 1's concepts. The next step in the roadmap is a small
project that pulls these nine chapters together. Back to the terminal — the
watcher is on `err1`.

Previous: **[Chapter 8 — Comprehensions](08-comprehensions.md)** ·
Next: **[Chapter 10 — Modules & imports](10-modules.md)**
