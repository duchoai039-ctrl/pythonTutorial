"""Loading, inspecting, and running exercises."""

from __future__ import annotations

import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

MARKER = "# I AM NOT DONE"
ROOT = Path(__file__).resolve().parent.parent
INFO = ROOT / "info.toml"
EXERCISES_DIR = ROOT / "exercises"
RUN_TIMEOUT = 15  # seconds; guards against accidental infinite loops


@dataclass
class Exercise:
    name: str
    dir: str
    hint: str

    @property
    def path(self) -> Path:
        return EXERCISES_DIR / self.dir / f"{self.name}.py"


@dataclass
class Result:
    ok: bool
    stdout: str
    stderr: str
    timed_out: bool = False


def load_exercises() -> list[Exercise]:
    data = tomllib.loads(INFO.read_text(encoding="utf-8"))
    return [
        Exercise(
            name=item["name"],
            dir=item["dir"],
            hint=item.get("hint", "").strip(),
        )
        for item in data.get("exercises", [])
    ]


def has_marker(ex: Exercise) -> bool:
    """True while the `# I AM NOT DONE` line is still present in the file."""
    try:
        text = ex.path.read_text(encoding="utf-8")
    except OSError:
        return False
    return any(line.strip() == MARKER for line in text.splitlines())


def run_exercise(ex: Exercise) -> Result:
    """Run the exercise as a script. It passes when it exits with code 0."""
    try:
        proc = subprocess.run(
            [sys.executable, str(ex.path)],
            capture_output=True,
            text=True,
            timeout=RUN_TIMEOUT,
            cwd=str(ROOT),
        )
    except subprocess.TimeoutExpired as exc:
        return Result(
            ok=False,
            stdout=exc.stdout or "",
            stderr="(timed out — is there an infinite loop?)",
            timed_out=True,
        )
    except OSError as exc:
        return Result(ok=False, stdout="", stderr=str(exc))
    return Result(ok=proc.returncode == 0, stdout=proc.stdout, stderr=proc.stderr)


def is_done(ex: Exercise) -> bool:
    return not has_marker(ex) and run_exercise(ex).ok


def find_by_name(exercises: list[Exercise], name: str) -> Exercise | None:
    for ex in exercises:
        if ex.name == name:
            return ex
    return None
