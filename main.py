"""Entry for make.fun's "One Line: The Funniest Excuse for Being Late".

Writes one excuse (at most 200 characters) to /output/entry.txt.
"""

import os
from pathlib import Path

MAX_CHARS = 200

LINE = (
    "Sorry I'm late. The bank robbers said we could go if there were no questions, "
    "and Neil had three."
)


def main() -> None:
    if not 1 <= len(LINE) <= MAX_CHARS or "\n" in LINE:
        raise SystemExit(f"LINE must be one line of 1 to {MAX_CHARS} characters")
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
