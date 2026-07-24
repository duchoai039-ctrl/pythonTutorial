# Pythonlings

A hands-on course that teaches Python — and later FastAPI — the way
[Rustlings](https://github.com/rust-lang/rustlings) teaches Rust: you read a
short page, then **fix small broken programs** until they pass. A watcher
walks you through them in order and reacts the instant you save.

Built for people who already know another language and want to get fluent in
Python fast.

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

## Layout

```
book/         short chapter pages you read before each set of exercises
exercises/    the broken programs you fix (this is the course)
solutions/    reference answers (for the teacher / when truly stuck)
plings/       the watcher/runner CLI (pure standard library, no deps)
info.toml     the ordered list of exercises + hints
ROADMAP.md    the full plan: Fundamentals → idiomatic Python → FastAPI
```

## Where it's going

See **[ROADMAP.md](ROADMAP.md)**. Shipped so far: **Phase 0 (setup)** and
**Chapter 1 (variables)**. The remaining chapters get added a phase at a time.

## For teachers

Reference answers are in [`solutions/`](solutions/), mirroring the exercise
layout. To add an exercise: drop a file in `exercises/<chapter>/`, then add a
matching block to `info.toml` and the watcher picks it up.
