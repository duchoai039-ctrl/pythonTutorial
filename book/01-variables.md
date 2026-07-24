# Chapter 1 — Variables

You already know what a variable is. This page is about how Python's take
on them differs from most languages you've used, so you don't fight it.

Exercises for this chapter: `variables1` … `variables5`.

## No declaration, no type keyword

There is no `let`, `var`, `const`, `int`, or `String`. A variable exists
the moment you assign to it:

```python
answer = 42
name = "Ada"
```

That's the whole story. `answer` is now a name bound to the integer `42`.

## Names are labels, not boxes

A variable in Python is a **label stuck onto an object**, not a typed box
that holds bytes. So you can re-stick the label onto a different object —
even one of a different type — any time:

```python
x = 10        # x labels an int
x = "ten"     # now x labels a str; totally fine
```

This is what people mean by "dynamically typed." The *value* has a type;
the *name* does not. (Later we'll add optional type hints — promises to
readers and tools — but they never restrict what you can assign.)

## f-strings: the way to build text

To drop values into a string, prefix it with `f` and use `{}`:

```python
name = "Ada"
count = 3
print(f"{name} has {count} messages")   # Ada has 3 messages
```

You can put any expression inside the braces: `f"{count * 2}"`. This is the
string tool you'll reach for 90% of the time.

## Multiple assignment and the swap idiom

Python assigns several names at once by packing the right side into a tuple
and unpacking it on the left:

```python
a, b = 1, 2
```

A direct consequence: swapping needs no temporary variable, because the
right side is fully evaluated before anything is assigned:

```python
a, b = b, a
```

Unpacking works for any sequence, not just tuples:

```python
width, height = [16, 9]
```

## Augmented assignment

The usual compound operators are here:

```python
total = 10
total += 5     # total = total + 5  -> 15
total *= 2     # -> 30
```

## There is no `const`

Python won't stop you from reassigning anything. The convention is to write
values you *intend* to keep constant in `UPPER_CASE`:

```python
MAX_USERS = 100
```

It's a promise between programmers, not something the language enforces.

## `None` is the no-value value

`None` is Python's null / nil. It's a real object (there's exactly one of
it), and the idiomatic test is `is` / `is not`, not `==`:

```python
result = None
if result is None:
    print("nothing yet")
```

Use `is None` because it checks identity against that one object, which is
both faster and immune to classes that redefine `==`.

---

That's enough to do the exercises. Head back to your terminal — the
watcher is waiting on `variables1`.

Next: **[Chapter 2 — Numbers & booleans](02-numbers.md)**
