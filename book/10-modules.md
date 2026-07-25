# Chapter 10 — Modules & imports

So far each exercise has been a single file. Real programs are split across
many files and lean on Python's huge standard library. A **module** is just a
`.py` file; a **package** is a folder of modules. This chapter is how you pull
them together.

Exercises for this chapter: `mod1` … `mod6`. Note the extra files in this
folder — `greetings.py` and the `shapes/` package — those are provided for you
to import from.

## Importing a module

```python
import math

math.sqrt(16)    # 4.0
math.pi          # 3.14159...
```

`import math` binds the name `math`; you reach into it with a dot. The standard
library ships hundreds of these — `math`, `random`, `datetime`, `json`,
`pathlib`, `collections`, and many more — no installation needed.

## Importing specific names

To use names without the module prefix, import them directly:

```python
from math import sqrt, gcd
sqrt(9)          # 3.0   — no "math." needed
```

And rename anything with `as`:

```python
import numpy as np
from math import factorial as fac
```

Avoid `from module import *` (import everything) — it dumps unknown names into
your file and makes it unclear where things came from.

## Your own modules

Because a module is just a `.py` file, importing your own code works the same
way. If `greetings.py` sits next to your script and defines `greet`:

```python
from greetings import greet, GREETING
greet("Ada")     # "Hello, Ada!"
```

## `if __name__ == "__main__"`

Here's a Python-specific idiom worth understanding. **Importing a file runs
it** — top to bottom. So if a module has code that should run only when you
*execute it directly* (not when another file imports it), you guard it:

```python
def main():
    ...

if __name__ == "__main__":
    main()
```

`__name__` is a special variable Python sets for you. When a file is run
directly, `__name__ == "__main__"`. When it's imported, `__name__` is the
module's name (e.g. `"greetings"`). The guard is what lets a file be *both* an
importable library and a runnable script.

## Packages

A **package** is a directory containing an `__init__.py` file (which can be
empty — its presence is what marks the folder as a package). You import from it
with a dotted path:

```python
from shapes.circle import circle_area
```

Here `shapes` is the folder, `circle` is `shapes/circle.py`, and `circle_area`
is a function defined inside it. Packages let you organise a big codebase into
a tree of modules.

## Where does Python look?

When you run a script, Python searches for imports in: the script's own
directory first, then the standard library, then installed third-party
packages (in your virtual environment). That's why importing `greetings` works
here — it's right next to the exercise — and why `uv` and virtual environments
matter once you start installing libraries like FastAPI.

---

That wraps up Phase 1's concepts. Next in the roadmap is a **project** — a
small command-line tool that puts chapters 1–10 to work in one program. Back to
the terminal — the watcher is on `mod1`.

Previous: **[Chapter 9 — Errors & exceptions](09-errors.md)** ·
Next: **[Chapter 11 — Type hints](11-type-hints.md)**
