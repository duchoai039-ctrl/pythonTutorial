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

- Exercises live in [`exercises/`](exercises/), grouped by chapter and run in
  the order set by [`info.toml`](info.toml).
- Each file starts with `# I AM NOT DONE`. Solve the **TASK** in the comments,
  then delete that marker line to advance.
- An exercise passes when the file runs with no error — most end in `assert`
  checks your code must satisfy.

### Commands

| Command | What it does |
| --- | --- |
| `uv run plings watch` | The main interactive loop. **Start here.** |
| `uv run plings list` | Show every exercise and its status. |
| `uv run plings run <name>` | Run a single exercise once. |
| `uv run plings hint <name>` | Reveal the hint for an exercise. |

## Curriculum

**86 exercises across 13 chapters, then a capstone project.** Each chapter is a
[book page](book/) you read, a set of drills, and reference solutions.

1. Variables · 2. Numbers & booleans · 3. Strings · 4. Control flow ·
5. Functions · 6. Lists & tuples · 7. Dicts & sets · 8. Comprehensions ·
9. Errors & exceptions · 10. Modules & imports · 11. Type hints ·
12. Nested data & JSON · 13. Idioms & shortcuts

Then **[Project 1 — a command-line to-do app](projects/01_todo/)**: you
implement one module and get a working, JSON-persisted CLI that ties chapters
5–13 together.

Type hints and JSON land inside the fundamentals on purpose — they're the
groundwork for the FastAPI phase, where both are everywhere.

## Layout

```
book/         short chapter pages you read before each set of exercises
exercises/    the broken programs you fix (this is the course)
solutions/    reference answers (for the teacher / when truly stuck)
projects/     capstone projects (start with 01_todo)
plings/       the watcher/runner CLI (pure standard library, no deps)
info.toml     the ordered list of exercises + hints
ROADMAP.md    the full plan: Fundamentals → idiomatic Python → FastAPI
```

## Where it's going

See **[ROADMAP.md](ROADMAP.md)**. Shipped so far: **Phase 0 (setup)** and all of
**Phase 1** — the 13 fundamentals chapters plus the to-do project. Still ahead:
Phase 2 (OOP, generators, decorators, context managers, dataclasses, file I/O),
Phase 3 (packaging, pytest, async, HTTP), and Phase 4 (**FastAPI**).

## For teachers

Reference answers are in [`solutions/`](solutions/), mirroring the exercise
layout (the project's reference `core.py` lives in
[`solutions/project_01_todo/`](solutions/project_01_todo/)).

To add an exercise: drop a file in `exercises/<chapter>/`, then add a matching
block to `info.toml` and the watcher picks it up. To add a chapter, also write a
`book/` page and link it from the neighbouring pages.
