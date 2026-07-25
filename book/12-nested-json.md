# Chapter 12 — Nested data & JSON

You now know lists and dicts individually. In the real world — and *especially*
on the web — they come **nested**: lists of dicts, dicts of lists, dicts of
dicts. That shape has a name you'll see everywhere: **JSON**. This chapter is
about navigating nested data and converting it to and from JSON text, which is
the last big prerequisite before FastAPI.

Exercises for this chapter: `data1` … `data7`.

## Reaching into nested data

You index in by chaining `[]`, mixing integer indices (lists) and keys (dicts):

```python
users = [{"name": "Ada", "age": 36}, {"name": "Bob", "age": 40}]
users[0]["name"]     # "Ada"    list index, then dict key

inventory = {"apple": {"qty": 10}}
inventory["apple"]["qty"]        # 10
inventory["apple"]["qty"] += 5   # inner dict is mutable — change in place
```

Read the access left to right, one layer at a time. If `users[0]` is a dict,
then `users[0]["name"]` is a key lookup on that dict.

## Iterating records

A **list of dicts** is the universal "table of records" shape. Loop it, and
comprehensions (Chapter 8) make transforms concise:

```python
products = [
    {"name": "pen", "price": 2},
    {"name": "book", "price": 8},
]

names = [p["name"] for p in products]
cheap = [p["name"] for p in products if p["price"] < 5]
total = sum(p["price"] for p in products)
```

## Building nested data

Grouping items into a **dict of lists** is common. The `setdefault` trick makes
the inner list on first sight, then appends:

```python
by_letter = {}
for word in words:
    by_letter.setdefault(word[0], []).append(word)
# {"a": ["apple", "avocado"], "b": ["banana"], ...}
```

## Safe access into messy data

Real payloads are often missing fields. Chained `[]` raises `KeyError` the
moment a layer is absent; `.get` (Chapter 7) lets you supply defaults:

```python
config.get("db", {}).get("host", "localhost")
```

Each `.get` returns `{}` when a layer is missing, so the next `.get` still
works instead of blowing up.

## JSON: the wire format

JSON is text that looks strikingly like Python literals. The `json` module
converts between Python objects and that text:

```python
import json

json.dumps(obj)             # Python object  -> JSON string
json.dumps(obj, indent=2)   # pretty-printed
json.loads(text)            # JSON string     -> Python object
```

The type mapping is what to remember:

| Python | JSON |
| --- | --- |
| `dict` | object `{ }` |
| `list` | array `[ ]` |
| `str` | string |
| `int` / `float` | number |
| `True` / `False` | `true` / `false` |
| `None` | `null` |

So the truthy Python `True` serialises to lowercase `true`, and `None` becomes
`null`:

```python
json.dumps({"active": True, "score": None})
# '{"active": true, "score": null}'
```

`json.loads` gives you back ordinary dicts and lists — nothing special — which
you then navigate exactly as above.

## The round trip

Parse in, transform, serialise out — that's the skeleton of every web handler:

```python
orders = json.loads(raw)                         # in
total = sum(o["amount"] for o in orders)         # transform
out = json.dumps({"orders": len(orders),         # out
                  "total": total})
```

When you reach FastAPI, the framework does the `json.loads`/`json.dumps` for
you and hands you Python objects (validated Pydantic models). But it's the same
idea underneath — and knowing it by hand means nothing about FastAPI will feel
like magic.

---

That's nested data and JSON — and the end of the extended fundamentals. Next in
the roadmap is the Phase 1 project. Back to the terminal — the watcher is on
`data1`.

Previous: **[Chapter 11 — Type hints](11-type-hints.md)**
