# Chapter 3 — Strings

You've used strings everywhere. Python's are a little different in two ways
that matter constantly: they're **immutable**, and they support **slicing**
with negative indices. Get comfortable with those and the rest is just
method names.

Exercises for this chapter: `strings1` … `strings6`.

## Indexing and slicing

A string is a sequence indexed from 0. Negative indices count from the end,
so you rarely compute `len(s) - 1`:

```python
s = "python"
s[0]     # "p"   first
s[-1]    # "n"   last
```

**Slicing** takes `s[start:stop]`, where `start` is inclusive and `stop` is
exclusive (same convention as `range`):

```python
s[1:4]   # "yth"   indices 1, 2, 3
s[:3]    # "pyt"   from the start
s[3:]    # "hon"   to the end
s[::-1]  # "nohtyp"  reversed (step of -1)
```

A slice never goes out of bounds — `s[1:100]` just stops at the end instead
of raising. (A single index like `s[100]` *does* raise, though.)

## Strings are immutable

You cannot change a string in place:

```python
s[0] = "J"      # TypeError!
```

Every "modifying" method actually **returns a new string** and leaves the
original untouched. So you must capture the result:

```python
s = "hello"
s.upper()       # "HELLO"  ... but s is still "hello"
s = s.upper()   # now s is "HELLO"
```

This is the single most common beginner surprise. If a string operation seems
to "do nothing," you probably forgot to assign its result.

## The everyday methods

All of these return new values; none mutate:

```python
"  hi  ".strip()          # "hi"       trim surrounding whitespace
"Hi".lower()              # "hi"
"hi".upper()              # "HI"
"banana".replace("a","o") # "bonono"   replaces ALL occurrences
"hello".startswith("he")  # True
"hello".endswith("lo")    # True
```

Methods chain, evaluated left to right:

```python
"  Hello ".strip().lower()   # "hello"
```

## split and join

`split` turns a string into a list; `join` turns a list back into a string:

```python
"red,green,blue".split(",")     # ["red", "green", "blue"]
"a b c".split()                 # ["a", "b", "c"]  (splits on any whitespace)
```

`join` trips people up: it's a method on the **separator**, and it takes the
list as its argument:

```python
" | ".join(["red", "green", "blue"])   # "red | green | blue"
```

Read it as "join these items *with* this separator." Not `list.join(sep)`.

## f-strings can format, too

Beyond dropping values in, an f-string can format them. Put a `:` and a spec
after the value:

```python
f"{3.5:.2f}"    # "3.50"   two decimal places
f"{7:03d}"      # "007"    zero-padded to width 3
f"{42:>6}"      # "    42"  right-aligned in width 6
f"{0.25:.0%}"   # "25%"    as a percentage
```

## Membership, length, counting

```python
"cat" in "the cat sat"        # True
len("the cat sat")            # 11
"the cat sat".count("t")      # 3
```

---

That's the chapter. Back to the terminal — the watcher is on `strings1`.

Previous: **[Chapter 2 — Numbers & booleans](02-numbers.md)** ·
Next: **[Chapter 4 — Control flow](04-control-flow.md)**
