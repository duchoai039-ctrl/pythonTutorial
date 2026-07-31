# Pythonlings

A hands-on course that teaches Python — and later FastAPI — the way
[Rustlings](https://github.com/rust-lang/rustlings) teaches Rust: you read a
short page, then **fix small broken programs** until they pass. A watcher walks
you through them in order and reacts the instant you save.

Built for people who already know another language and want to get fluent in
Python fast — so it leans into what's *different* about Python rather than
re-explaining what a variable is.

## Quick start

```bash
# 1. Install uv (see book/00-setup.md for Windows / details)
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. From this folder, set up Python and the runner
uv python install 3.12
uv sync

# 3. Start the watcher and follow along
uv run plings watch
```

Then open the exercise it names (it starts with `exercises/00_intro/intro1.py`)
in your editor, do what the comments say, and save. Full walkthrough:
**[book/00-setup.md](book/00-setup.md)**.

## How it works

- Exercises live in [`exercises/`](exercises/), grouped by chapter. Each chapter
  folder carries its own `manifest.toml` (its drills + hints, in order); the
  watcher reads them all in folder order.
- Each file starts with `# I AM NOT DONE`. Solve the **TASK** in the comments,
  then delete that marker line to advance.
- An exercise passes when the file runs with no error — most end in `assert`
  checks your code must satisfy.

### Commands

| Command | What it does |
| --- | --- |
| `uv run plings watch` | The main interactive loop. **Start here.** |
| `uv run plings status` | Progress across all three tiers (drills, challenges, projects). |
| `uv run plings list` | Show every drill and its status. |
| `uv run plings run <name>` | Run a single drill once. |
| `uv run plings hint <name>` | Reveal the hint for a drill. |

## Curriculum

The course teaches on **three tiers**, from learning the syntax to thinking like
a programmer:

- **Drills** ([`exercises/`](exercises/)) — 86 across 13 chapters. Small,
  fill-in-the-blank, watched by `plings`. Build syntax & idiom fluency.
- **Challenges** ([`challenges/`](challenges/)) — one real problem each, almost
  no scaffolding: *you* pick the approach. The intermediate, think-for-yourself
  tier.
- **Projects** ([`projects/`](projects/)) — three per phase, increasing in
  difficulty, often games. Multi-file programs where you own the design.

**Phase 1 chapters:** 1. Variables · 2. Numbers & booleans · 3. Strings ·
4. Control flow · 5. Functions · 6. Lists & tuples · 7. Dicts & sets ·
8. Comprehensions · 9. Errors & exceptions · 10. Modules & imports ·
11. Type hints · 12. Nested data & JSON · 13. Idioms & shortcuts.

**Phase 1 challenges:** caesar cipher, roman numerals, balanced brackets, word
frequency, list flattening.

**Phase 1 projects:** 01 to-do app (warm-up) → 02 Conway's Game of Life →
**03 Sudoku solver** (backtracking — the hard one).

Type hints and JSON land inside the fundamentals on purpose — they're the
groundwork for the FastAPI phase, where both are everywhere.

## Layout

```
book/         short chapter pages you read before each set of drills
exercises/    tier 1 — the drills you fix (watched by plings)
              each chapter folder has a manifest.toml: its drills + hints, in order
challenges/   tier 2 — one-problem, design-it-yourself katas (challenges/run.py)
projects/     tier 3 — multi-file projects, 3 per phase (each has its own check.py)
solutions/    reference answers, mirroring exercises/, challenges/, and projects/
plings/       the watcher/runner CLI (pure standard library, no deps)
ROADMAP.md    the full plan: Fundamentals → idiomatic Python → FastAPI
```

Drills run through `uv run plings watch`. Challenges and projects are standalone
— `cd` into them and run `python run.py` / `python check.py` (or `uv run
python ...`).

## Where it's going

See **[ROADMAP.md](ROADMAP.md)**. Shipped so far: **Phase 0 (setup)** and all of
**Phase 1** — the 13 fundamentals chapters plus the to-do project. Still ahead:
Phase 2 (OOP, generators, decorators, context managers, dataclasses, file I/O),
Phase 3 (packaging, pytest, async, HTTP), and Phase 4 (**FastAPI**).

## For teachers

Reference answers are in [`solutions/`](solutions/), mirroring the exercise
layout (the project's reference `core.py` lives in
[`solutions/project_01_todo/`](solutions/project_01_todo/)).

To add a drill: drop a file in `exercises/<chapter>/`, then add a matching block
to that chapter's `manifest.toml` and the watcher picks it up. To add a chapter:
create a new numbered `exercises/NN_name/` folder with its own `manifest.toml`
(nothing central to edit), then write a `book/` page and link it from the
neighbouring pages.
