"""Small terminal UI helpers: color and layout, with no third-party deps."""

from __future__ import annotations

import os
import sys

_TTY = sys.stdout.isatty()
_USE_COLOR = _TTY and os.environ.get("NO_COLOR") is None


def _wrap(code: str):
    def paint(text: str) -> str:
        if not _USE_COLOR:
            return text
        return f"\033[{code}m{text}\033[0m"

    return paint


bold = _wrap("1")
dim = _wrap("2")
red = _wrap("31")
green = _wrap("32")
yellow = _wrap("33")
blue = _wrap("34")
cyan = _wrap("36")


def clear() -> None:
    """Clear the screen in watch mode. No-op when output isn't a terminal."""
    if _TTY:
        sys.stdout.write("\033[2J\033[3J\033[H")
        sys.stdout.flush()


def progress_bar(done: int, total: int, width: int = 16) -> str:
    filled = 0 if total == 0 else round(done / total * width)
    return "[" + green("█" * filled) + dim("░" * (width - filled)) + "]"


def indent(text: str, prefix: str = "    ") -> str:
    return "\n".join(prefix + line for line in text.splitlines())
