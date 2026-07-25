# Chapter 13 — Idioms & shortcuts

A grab-bag of small, high-frequency idioms that experienced programmers reach
for constantly in Python. None are hard; together they're the difference
between writing Python that *works* and Python that reads like a native wrote
it. They build on functions (Ch.5) and the collections (Ch.6–8).

Exercises for this chapter: `idiom1` … `idiom6`.

## Lambdas: tiny inline functions

A `lambda` is an anonymous, single-expression function:

```python
square = lambda n: n * n        # same as: def square(n): return n * n
```

Assigning a lambda to a name like that is legal but pointless — just use `def`.
Lambdas earn their keep when passed *to another function*, which is next.

## `key=` — sorting and comparing by a computed value

This is the idiom to remember. `sorted`, `min`, and `max` all take a `key=`
function that says *what to compare*:

```python
sorted(words, key=len)                    # by length
sorted(people, key=lambda p: p["age"])    # by a dict field
max(people, key=lambda p: p["age"])       # the item with the biggest age
sorted(words, key=str.lower)              # case-insensitive
```

The key function is called once per item; its return value drives the ordering.
Add `reverse=True` for descending.

## `zip` — walk sequences in parallel

`zip` pairs items from several iterables, stopping at the shortest:

```python
for name, score in zip(names, scores):
    ...

list(zip([1, 2], ["x", "y"]))    # [(1, 'x'), (2, 'y')]
dict(zip(keys, values))          # build a dict from two lists
```

It's the clean answer whenever you're tempted to loop over indices to line two
lists up.

## Merging dicts with `**`

Spread one dict into another to merge them. **Later keys win**, and you get a
new dict — the originals are untouched:

```python
settings = {**defaults, **overrides}
```

This is the canonical "defaults plus overrides" move (config, function options,
API params). Python 3.9+ also spells it `defaults | overrides`.

## Spreading with `*` in literals

The same spread works in list/tuple/set literals to inline another iterable:

```python
joined = [*first, *second]       # concatenate
framed = [0, *middle, 99]        # splice with extras around it
combined = {*set_a, *set_b}      # union via spread
```

## Unpacking at the call site: `f(*args)`, `f(**kwargs)`

Chapter 5 showed `*args`/`**kwargs` in a function *definition*. The mirror image
happens at the *call*: `*` spreads a list into positional arguments, `**`
spreads a dict into keyword arguments:

```python
def point(x, y): ...

coords = [3, 4]
point(*coords)          # same as point(3, 4)

opts = {"x": 3, "y": 4}
point(**opts)           # same as point(x=3, y=4)
```

You'll see this everywhere — forwarding arguments, applying a config dict to a
constructor, adapting data to a function's signature.

---

That's the end of the extended fundamentals. You now have every building block
you need for the **Phase 1 project**: a small command-line to-do app that ties
chapters 1–13 together. See **[projects/01_todo/README.md](../projects/01_todo/README.md)**.

Back to the terminal — the watcher is on `idiom1`.

Previous: **[Chapter 12 — Nested data & JSON](12-nested-json.md)**
