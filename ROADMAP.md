# Roadmap

The full course plan. Phases ship one at a time.

## Three tiers of practice

The course teaches on three levels, from "learn the syntax" to "think like a
programmer":

1. **Drills** — `exercises/`, one per concept. Small, fill-in-the-blank, watched
   by `plings`. Build syntax and idiom familiarity.
2. **Challenges** — `challenges/`. One real problem each, almost no scaffolding:
   *you* choose the approach (a stack? recursion? which data structure?). The
   intermediate tier where thinking starts.
3. **Projects** — `projects/`. **Three per phase, increasing in difficulty**,
   often games. Multi-file programs where you own the design. The last one in
   each phase is meant to be genuinely hard.

Every chapter is a book page (`book/`) plus drills, with matching answers in
`solutions/`.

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

**Challenges** ([`challenges/phase1/`](challenges/phase1/)) ✅ — `caesar_cipher`,
`roman_to_int`, `balanced_brackets`, `word_frequency`, `flatten`.

**Projects** (increasing difficulty):
- ✅ **01 · To-do app** ([`projects/01_todo/`](projects/01_todo/)) — warm-up
  integration. Implement `todo/core.py`; CLI + JSON storage provided.
- ✅ **02 · Conway's Game of Life**
  ([`projects/02_game_of_life/`](projects/02_game_of_life/)) — grid logic and
  pure functions; build each generation from the old one without mutating it.
- ✅ **03 · Sudoku solver** ([`projects/03_sudoku/`](projects/03_sudoku/)) —
  the hard one: backtracking, recursion, search. Implement `sudoku/core.py`.

## Phase 2 — Intermediate / idiomatic Python
- ⬜ Classes & OOP, dunder methods
- ⬜ Iterators & generators (`yield`)
- ⬜ Decorators
- ⬜ Context managers (`with`)
- ⬜ Advanced typing (Generics, `Protocol`, `TypedDict`) — basics now in Ch.11
- ⬜ Dataclasses (in depth) & enums
- ⬜ File I/O and paths
- ⬜ A tour of the standard library (`collections`, `itertools`, `pathlib`…)
- ⬜ Challenges: OOP/iterator/generator katas
- ⬜ Projects (increasing difficulty): a card-deck / bank-account model → a
  text-adventure engine → **chess** (the OOP showcase: pieces, board, move
  rules — the hard one).

## Phase 3 — Real-world toolbelt
- ⬜ Virtual envs & packaging with uv
- ⬜ Testing with pytest (writing your own tests)
- ⬜ Logging
- ⬜ `async` / `await` fundamentals
- ⬜ HTTP basics (making and understanding requests)
- ⬜ Challenges: testing & async katas
- ⬜ Projects (increasing difficulty): a CLI tool with tests → a web scraper →
  an async job runner / port scanner (the hard one).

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
- ⬜ Challenges: endpoint / validation katas
- ⬜ Projects (increasing difficulty): a URL shortener → a notes/CRUD API with a
  database → a full auth'd JSON API with tests & deployment (the hard one).

---

**Teaching each phase:** ask for "the next chapter" (drills), "a challenge", or
"the next project". Drills get a book page + exercises + solutions, wired into
that chapter's `exercises/<chapter>/manifest.toml`; challenges and projects are
standalone with their own runner/checks.
