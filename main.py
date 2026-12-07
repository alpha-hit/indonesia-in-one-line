#!/usr/bin/env python3
"""Indonesia in One Line.

make.fun entry for competition u-rainaaprilia-indonesia-in-one-line-13ce195d.
The program reads its own repository, measures it honestly, and sums up
Indonesia in exactly one line, computed from real numbers: the repo's own
file and line counts set against the archipelago's island count, languages
and time zones. The same repository always produces the same line.
Writes the one-liner to /output/entry.txt and prints it.
The entry line is original work, written for this entry.
"""

import os
from pathlib import Path

# Fixed facts about Indonesia, as commonly cited:
# about 17,508 islands, 700+ living languages, 3 time zones.
ISLANDS = 17508
LANGUAGES = 700
TIME_ZONES = 3


def measure(root: Path) -> dict:
    """Count the repo's Python files and lines."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    for path in py_files:
        total_lines += len(path.read_text(encoding="utf-8", errors="ignore").splitlines())
    return {
        "files": len(py_files),
        "lines": total_lines,
    }


def one_line(stats: dict) -> str:
    """Indonesia in one line, computed from real numbers."""
    files = stats["files"]
    lines = stats["lines"]
    file_word = "file" if files == 1 else "files"
    islands_per_line = ISLANDS / lines
    return (
        f"Indonesia is {ISLANDS:,} islands, {LANGUAGES}+ languages and "
        f"{TIME_ZONES} time zones held together by one pot of rendang — and "
        f"this repo squeezed the whole archipelago into {files} Python "
        f"{file_word} and {lines} lines, about {islands_per_line:.0f} "
        f"islands per line, while somewhere a volcano sneezes ash onto "
        f"somebody's laundry and nobody even looks up."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = one_line(measure(root))
    assert line.count("\n") == 0, "the entry must be exactly one line"
    assert len(line) > 40, "the entry is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
