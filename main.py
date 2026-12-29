"""Snooze Button, Now CEO — a one-line excuse for being late on Monday.

Writes the entry sentence to ``entry.txt`` inside the output directory
(``/output`` by default, overridable via ``MAKEFUN_OUTPUT_DIR``), then
reads it back and asserts the content is exactly as expected.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late: my alarm resigned, my keys are in witness protection, "
    "and Monday just promoted my snooze button to CEO."
)


def output_dir() -> Path:
    """Return the output directory, honoring MAKEFUN_OUTPUT_DIR.

    An empty override is treated as unset so a stray blank environment
    variable cannot redirect the entry into the current directory.
    """
    override = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(override) if override else Path("/output")


def main() -> None:
    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    written = target.read_text(encoding="utf-8")
    assert written.endswith("\n"), "entry.txt must end with a newline"
    body = written[:-1]
    assert body == ENTRY, "entry.txt content does not match the entry sentence"
    assert 1 <= len(body) <= 160, "entry must be between 1 and 160 characters"


if __name__ == "__main__":
    main()
