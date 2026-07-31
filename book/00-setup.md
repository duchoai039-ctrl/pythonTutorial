# Chapter 0 — Setup

Welcome. This course works like **Rustlings**: you read a short page, then
fix a series of small broken Python programs. A watcher walks you through
them one at a time, in order, and tells you the moment each one passes.

You only need three things installed: **uv**, a **terminal**, and an
**editor**.

## 1. Install uv

`uv` is a single tool that manages your Python version, your virtual
environment, and your dependencies. It saves beginners from the classic
"which python am I even running?" pain.

**macOS / Linux:**

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Windows (PowerShell):**

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen your terminal, then check it works:

```bash
uv --version
```

## 2. Get the course and its Python

From inside this course folder, let uv set everything up:

```bash
uv python install 3.12
uv sync
```

`uv sync` reads `pyproject.toml`, creates a `.venv/` for you, and installs
the `plings` command. You never have to "activate" anything — `uv run`
handles it.

## 3. Pick an editor

[VS Code](https://code.visualstudio.com/) with the **Python** extension is
the easy default, but anything works. The only thing that matters is that
saving a file writes it to disk — that's what the watcher reacts to.

## 4. Start the watcher

```bash
uv run plings watch
```

You should see the first exercise, **intro1**, appear. Leave this running
in one terminal, open the exercise file in your editor beside it, and
follow the instructions inside the file.

> Prefer not to type `uv run` each time? `uv run plings watch` and
> `python -m plings watch` (inside the venv) do the same thing.

## How each exercise works

- Every exercise file starts with a line: `# I AM NOT DONE`.
- That marker means "I haven't finished this yet," so the watcher waits.
- Do the **TASK** described in the file's comments.
- When it runs cleanly, **delete the `# I AM NOT DONE` line** and save.
- The watcher turns green and moves you to the next exercise.

An exercise "passes" when the file runs with no error. Most files end in
`assert` statements — those are the checks your code has to satisfy.

## The commands

| Command | What it does |
| --- | --- |
| `uv run plings watch` | The main loop. Start here. |
| `uv run plings status` | Overall progress: drills, challenges, and projects. |
| `uv run plings list` | Show every drill and whether it passes. |
| `uv run plings run <name>` | Run a single drill once. |
| `uv run plings hint <name>` | Reveal the hint for a drill. |

Later, once you finish the drills, `challenges/` and `projects/` are separate
folders you run directly — but `plings status` always shows your progress across
all three.

Stuck for more than a few minutes? Run the hint. Getting unstuck fast is
more important than being stubborn.

Next up: **[Chapter 1 — Variables](01-variables.md)**.
