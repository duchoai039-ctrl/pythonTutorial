# Roadmap

The full course plan. Phases ship one at a time. Each chapter is a book
page (`book/`) plus a set of exercises (`exercises/`) with matching answers
(`solutions/`). Every phase ends in a small project that combines what came
before.

Status legend: ✅ shipped · 🔜 next · ⬜ planned

## Phase 0 — Setup ✅
- Install uv, editor, run the watcher, learn the `# I AM NOT DONE` mechanic.

## Phase 1 — Fundamentals
The "Rust Book ch. 1–9" equivalent, tuned for people who already program.

- ✅ **1. Variables** — dynamic typing, rebinding, f-strings, unpacking,
  augmented assignment, constants-by-convention, `None`.
- ✅ **2. Numbers & booleans** — `//` vs `/`, `%`, `**`, unlimited ints,
  truthiness, `and`/`or` returning operands, chained comparisons.
- ✅ **3. Strings** — indexing/slicing, immutability, common methods,
  `split`/`join`, f-string formatting, membership.
- ✅ **4. Control flow** — `if`/`elif`/`else`, ternary, `for`/`range`,
  `enumerate`, `while`, `break`/`continue`, `for...else`, `match`.
- ✅ **5. Functions** — return/`None`, defaults & keyword args, the mutable
  default trap, tuple returns, `*args`/`**kwargs`, scope & `global`.
- ✅ **6. Lists & tuples** — mutation & methods, `sort` vs `sorted`,
  reference-vs-copy, tuples & the 1-tuple comma, star unpacking, builtins.
- ✅ **7. Dicts & sets** — lookup vs `.get`, iteration & insertion order,
  the counting idiom, `update`/`pop`/`del`, set algebra, dedup.
- ✅ **8. Comprehensions** — list/dict/set, filter vs transform, generator
  expressions with `sum`/`any`/`all`, flattening, when NOT to.
- ✅ **9. Errors & exceptions** — `try`/`except`/`else`/`finally`, `as`,
  tuple-catch, `raise`, custom exceptions, EAFP.
- ✅ **10. Modules & imports** — `import`/`from`/`as`, own modules, the
  `if __name__` guard, packages, the import search path.
- ✅ **11. Type hints** — variable & function annotations, `list[int]`/
  `dict[str, int]`, `X | None`, not-enforced-at-runtime, dataclasses preview.
  *(Pulled forward from Phase 2 because FastAPI is built on type hints.)*
- ✅ **12. Nested data & JSON** — nested indexing, records, group-by,
  `json.dumps`/`loads`, the type mapping, the parse→transform→serialize loop.
- ✅ **13. Idioms & shortcuts** — `lambda`, `sorted`/`max` with `key=`, `zip`,
  dict merge `{**a, **b}`, `*`/`**` spreading in literals and calls.
- ✅ **Project:** a command-line to-do app —
  [`projects/01_todo/`](projects/01_todo/). Implement `todo/core.py`; a CLI and
  JSON storage are provided. Combines Ch.5–13.

## Phase 2 — Intermediate / idiomatic Python
- ⬜ Classes & OOP, dunder methods
- ⬜ Iterators & generators (`yield`)
- ⬜ Decorators
- ⬜ Context managers (`with`)
- ⬜ Advanced typing (Generics, `Protocol`, `TypedDict`) — basics now in Ch.11
- ⬜ Dataclasses (in depth) & enums
- ⬜ File I/O and paths
- ⬜ A tour of the standard library (`collections`, `itertools`, `pathlib`…)
- ⬜ **Project:** parse and report on a real data file.

## Phase 3 — Real-world toolbelt
- ⬜ Virtual envs & packaging with uv
- ⬜ Testing with pytest (writing your own tests)
- ⬜ Logging
- ⬜ `async` / `await` fundamentals
- ⬜ HTTP basics (making and understanding requests)

## Phase 4 — FastAPI
- ⬜ First endpoint, running with uvicorn
- ⬜ Path & query parameters
- ⬜ Pydantic models
- ⬜ Request bodies & validation
- ⬜ Dependency injection
- ⬜ Databases with SQLModel
- ⬜ Auth
- ⬜ Testing an API
- ⬜ Deployment
- ⬜ **Project:** a small but complete JSON API.

---

**Teaching each phase:** ask for "the next chapter" and the exercises,
book page, and solutions get added, with the manifest (`info.toml`)
extended so the watcher picks them up automatically.
