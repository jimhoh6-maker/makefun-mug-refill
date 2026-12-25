"""Mug offline — write the one-line entry to ``entry.txt``.

Personality buffering is funny; a malformed submission is not. This
script validates :data:`LINE` — one line, at most 159 characters — with
:func:`_validate` before writing anything, and :func:`main` turns a
validation failure into a stderr message plus exit code ``1``.

On success the entry is written to ``/output/entry.txt`` for the bounty
runner, falling back to ``./output/entry.txt`` when ``/output`` cannot be
created or written, as on a local machine.
"""

import sys
from pathlib import Path

LINE = "Mug empty, brain offline, personality buffering — refill run, please, before I start answering emails with emojis."
MAX_CHARS = 159
ENTRY_FILENAME = "entry.txt"

__all__ = ["LINE", "MAX_CHARS", "ENTRY_FILENAME", "main"]


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code."""
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
