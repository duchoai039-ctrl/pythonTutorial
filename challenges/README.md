# Challenges

The **middle tier** of the course, sitting between the drills and the projects:

```
drills (exercises/)   →   CHALLENGES (here)   →   projects/
small, syntax-focused     one real problem,        big, multi-file,
fill-in-the-blank         you design the approach  design-it-yourself
```

A drill teaches you *that* `dict.get` exists. A challenge makes you *decide*
whether a dict, a set, a stack, or recursion is the right tool — and then build
it with almost no hand-holding. That decision-making is the whole point.

## How they work

Each challenge is a single self-contained file in [`phase1/`](phase1/): a
problem statement, one function to implement, and its own tests at the bottom.
There are **no step-by-step TODOs and no answer-giving hints** — just a nudge
about what to think about.

Implement the function, then run the file:

```bash
python phase1/flatten.py        # or: uv run python phase1/flatten.py
```

It prints `<name> ok` when your solution passes. To run them all at once:

```bash
python run.py                   # every phase-1 challenge
python run.py roman             # just the ones matching "roman"
```

## Phase 1 challenges

Roughly easy → hard. They only need concepts from chapters 1–13.

| Challenge | The thinking it exercises |
| --- | --- |
| `caesar_cipher` | modular arithmetic (wrap-around), leaving data untouched |
| `roman_to_int` | scanning with look-ahead; spotting the special case |
| `balanced_brackets` | choosing the right data structure (a stack) |
| `word_frequency` | counting, then sorting by two keys at once |
| `flatten` | recursion over an arbitrarily nested structure |

Stuck? That's expected — sit with it. Re-read the relevant book chapter, try the
smallest version of the problem first, and print things to see what's happening.
Reference solutions live in
[`solutions/challenges/phase1/`](../solutions/challenges/phase1/) — but reach for
them last, not first.
