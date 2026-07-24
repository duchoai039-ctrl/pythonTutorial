# Chapter 4 — Control flow

The shapes are familiar — branches and loops — but Python spells them without
parentheses or braces, and adds a few constructs you probably haven't met:
the value-first ternary, `for ... else`, and `match`.

Exercises for this chapter: `flow1` … `flow7`.

## Indentation is the block

There are no `{ }` and no parentheses around conditions. A colon opens a
block; indentation (4 spaces, consistently) *is* the block:

```python
if score >= 90:
    grade = "A"
elif score >= 80:      # "else if" is one word: elif
    grade = "B"
else:
    grade = "F"
```

Any truthy value works as a condition, so `if items:` means "if the list is
non-empty" (see Chapter 2 on truthiness).

## The ternary reads value-first

Python's conditional *expression* puts the result before the condition:

```python
parity = "even" if n % 2 == 0 else "odd"
```

Read it left to right: "even, if n is even, otherwise odd." That word order
is the opposite of the `cond ? a : b` you may know.

## `for` is for-each

Python's `for` iterates over the items of a sequence — there's no C-style
`for (i = 0; ...)`. To count with integers, iterate a `range`, whose stop is
**exclusive**:

```python
range(5)         # 0, 1, 2, 3, 4
range(2, 6)      # 2, 3, 4, 5
range(0, 10, 2)  # 0, 2, 4, 6, 8

total = 0
for i in range(1, 101):   # 1..100 inclusive
    total += i            # 5050
```

### enumerate: index *and* value

If you catch yourself writing `for i in range(len(items))`, reach for
`enumerate` instead — it yields `(index, value)` pairs:

```python
for i, letter in enumerate(["a", "b", "c"]):
    print(i, letter)      # 0 a / 1 b / 2 c

for i, letter in enumerate(letters, start=1):   # index starts at 1
    ...
```

## `while`, `break`, `continue`

`while` loops as long as its condition is truthy (there is no do-while):

```python
while n > 0:
    n //= 2

for i in range(1, 11):
    if i % 2 == 0:
        continue     # skip to the next iteration
    if i > 7:
        break        # leave the loop entirely
```

## `for ... else` / `while ... else`

An unusual one: a loop can carry an `else` that runs **only if the loop
finished without `break`**. It's the clean way to say "we searched and found
nothing":

```python
for x in numbers:
    if x > 10:
        found = x
        break
else:
    found = -1        # only runs if we never broke
```

If that reads oddly at first, you're not alone — but it beats juggling a
separate `found = False` flag.

## `match` — structural pattern matching

Since Python 3.10, `match` handles what a `switch` would, with no
fall-through. `case _` is the default:

```python
match command:
    case "start":
        action = "running"
    case "stop":
        action = "halted"
    case _:
        action = "unknown"
```

`match` can also destructure tuples, lists, and objects and bind variables in
a pattern — powerful stuff we'll return to once you know more data types.

---

That's the chapter. Back to the terminal — the watcher is on `flow1`.

Previous: **[Chapter 3 — Strings](03-strings.md)** ·
Next: **[Chapter 5 — Functions](05-functions.md)**
