# Chapter 6 — Lists & tuples

Now we start on collections. Lists are Python's everyday resizable array;
tuples are their immutable cousin. The mechanics are familiar — the things to
internalise are **mutation semantics** (lists are shared by reference) and a
couple of method gotchas.

Exercises for this chapter: `lists1` … `lists7`.

## Lists: ordered and mutable

A list holds items in order and can grow, shrink, and change. Indexing and
slicing work exactly like strings (Chapter 3), including negative indices —
but because lists are **mutable**, you can also assign to them:

```python
nums = [1, 2, 3]
nums[0] = 10       # -> [10, 2, 3]   (strings couldn't do this)
nums[1:] = [5, 6]  # slice assignment also works
```

Lists can hold mixed types (`[1, "two", 3.0]`), though in practice you
usually keep them homogeneous.

## The core methods

All of these **mutate in place**:

```python
xs.append(x)       # add one item to the end
xs.extend([a, b])  # add each item of an iterable
xs.insert(i, x)    # insert so x lands at index i
xs.pop()           # remove & return the last item (pop(i) for a given index)
xs.remove(x)       # delete the first item equal to x
xs.reverse()       # reverse in place
```

Note `append` vs `extend`: `append([1, 2])` adds the *list* as a single
element; `extend([1, 2])` adds `1` and `2` separately.

## ⚠ `.sort()` returns `None`

`sort()` sorts the list **in place** and returns `None`. This trips people up
constantly:

```python
data = [3, 1, 2]
result = data.sort()   # BUG: result is None! (data is now [1, 2, 3])
```

If you want a **new** sorted list and to leave the original alone, use the
builtin `sorted()`:

```python
sorted(data)                 # -> new list, data unchanged
sorted(data, reverse=True)   # descending
```

Same pattern applies to `reverse()` (in place) vs `reversed()` (returns an
iterator).

## ⚠ Assignment doesn't copy

This is the big one. A list is passed around **by reference**. Assigning it to
a new name just makes a second label for the *same* list:

```python
a = [1, 2]
b = a          # NOT a copy — same list
b.append(3)
a              # [1, 2, 3]   ← changed through b
a is b         # True
```

To get an independent copy, ask for one explicitly:

```python
b = a.copy()   # or a[:]  or  list(a)
```

(This is also why a mutable default argument was dangerous back in Chapter 5.)

## Tuples: immutable sequences

A tuple is an ordered sequence that **cannot be changed** after creation. It's
written with commas — parentheses are usually optional:

```python
point = (3, 4)
pair = 3, 4        # same thing, the commas make it a tuple
x, y = point       # unpacking (you've seen this since Chapter 1)
```

Two things to know:

- A **one-element** tuple needs a trailing comma — the comma, not the
  parentheses, is what makes it a tuple:

  ```python
  solo = (42,)   # a 1-tuple
  not_a_tuple = (42)   # just the int 42
  ```

- Because they're immutable (and hashable), tuples can be used as dict keys
  and set members — lists cannot. More on that next chapter.

Reach for a tuple when you have a fixed-size record ("this is a point, always
two numbers") and a list when you have a growing/shrinking collection.

## Star unpacking

Unpacking can capture "the rest" into a list with a starred name:

```python
first, *rest = [1, 2, 3, 4]    # first = 1,  rest = [2, 3, 4]
*init, last  = [1, 2, 3, 4]    # init = [1, 2, 3],  last = 4
a, *mid, b   = [1, 2, 3, 4]    # a = 1, mid = [2, 3], b = 4
```

Exactly one starred name is allowed, and it always binds a list.

## Useful builtins

```python
len(xs)                 # number of items
sum(xs)                 # total (numbers)
min(xs), max(xs)        # smallest / largest
x in xs                 # membership test -> bool
sorted(xs, reverse=...) # new sorted list
```

---

That's the chapter. Back to the terminal — the watcher is on `lists1`.

Previous: **[Chapter 5 — Functions](05-functions.md)** ·
Next: **[Chapter 7 — Dicts & sets](07-dicts-sets.md)**
