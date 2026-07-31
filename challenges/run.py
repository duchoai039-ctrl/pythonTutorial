"""Run the challenges and report which pass.

    python run.py              # run every phase-1 challenge
    python run.py roman        # run only challenges whose name contains "roman"

Each challenge is a single self-contained file: a problem, a function for you to
implement, and its own tests. Open one, implement the function, and run it
directly (`python phase1/flatten.py`) or use this runner to see them all at once.

Challenges are deliberately under-scaffolded — the point is to work out the
approach yourself, not fill in a blank.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PHASE_DIR = HERE / "phase1"


def main(argv: list[str]) -> int:
    files = sorted(PHASE_DIR.glob("*.py"))
    if argv:
        files = [f for f in files if argv[0] in f.stem]
    if not files:
        print("no matching challenges")
        return 2

    passed = 0
    for f in files:
        proc = subprocess.run(
            [sys.executable, str(f)], capture_output=True, text=True
        )
        if proc.returncode == 0:
            print(f"  ✓  {f.stem}")
            passed += 1
        else:
            lines = (proc.stderr or proc.stdout).strip().splitlines()
            tail = lines[-1] if lines else "(no output)"
            print(f"  ✗  {f.stem}  ->  {tail}")

    print(f"\n  {passed}/{len(files)} challenges passing")
    return 0 if passed == len(files) else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
