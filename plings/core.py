"""Loading, inspecting, and running exercises."""

from __future__ import annotations

import subprocess
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path

MARKER = "# I AM NOT DONE"
ROOT = Path(__file__).resolve().parent.parent
EXERCISES_DIR = ROOT / "exercises"
MANIFEST_NAME = "manifest.toml"  # one per chapter, co-located with its drills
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
    """Load every chapter's manifest.toml, in folder order (00_, 01_, ...).

    Each chapter owns exercises/<chapter>/manifest.toml, so the drill list grows
    by adding folders — no central file to edit. A chapter's position comes from
    its (zero-padded, numbered) folder name; order within a chapter comes from
    its manifest.
    """
    out: list[Exercise] = []
    for chapter in sorted(p for p in EXERCISES_DIR.iterdir() if p.is_dir()):
        manifest = chapter / MANIFEST_NAME
        if not manifest.exists():
            continue
        data = tomllib.loads(manifest.read_text(encoding="utf-8"))
        for item in data.get("exercises", []):
            out.append(
                Exercise(
                    name=item["name"],
                    dir=chapter.name,
                    hint=item.get("hint", "").strip(),
                )
            )
    return out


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


# --- the other two tiers: challenges/ and projects/ -----------------------

CHALLENGES_DIR = ROOT / "challenges"
PROJECTS_DIR = ROOT / "projects"


def run_path(path: Path, cwd: Path | None = None) -> bool:
    """Run a Python file as a script; return True if it exits with code 0."""
    try:
        proc = subprocess.run(
            [sys.executable, str(path)],
            capture_output=True,
            text=True,
            timeout=RUN_TIMEOUT,
            cwd=str(cwd) if cwd else None,
        )
    except (subprocess.TimeoutExpired, OSError):
        return False
    return proc.returncode == 0


def challenge_files() -> list[Path]:
    """Every challenge file (challenges/<phase>/*.py). A challenge is 'done' when
    it runs cleanly."""
    if not CHALLENGES_DIR.exists():
        return []
    return sorted(p for p in CHALLENGES_DIR.glob("*/*.py") if p.name != "__init__.py")


def project_dirs() -> list[Path]:
    """Every project directory that carries a check.py. A project is 'done' when
    its check.py exits 0."""
    if not PROJECTS_DIR.exists():
        return []
    return sorted(
        d for d in PROJECTS_DIR.iterdir() if d.is_dir() and (d / "check.py").exists()
    )
