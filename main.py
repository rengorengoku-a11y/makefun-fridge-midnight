#!/usr/bin/env python3
"""Write the one-line entry for One Line: The Fridge at Midnight.

Gate: /output/entry.txt must be UTF-8 text of 1 to 280 characters,
not only whitespace. This script writes exactly one sentence plus a
trailing newline, honoring $MAKEFUN_OUTPUT_DIR when set.
"""

import os
from pathlib import Path

LINE = (
    "At midnight I open the fridge, eat three spoonfuls of Nutella, "
    "and smooth the top flat."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line length {len(LINE)} outside 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"
    assert LINE.count(".") == 1 and LINE.endswith("."), "exactly one sentence"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")

    # Read back and verify exactly what the sealed scorer will see:
    # UTF-8 decodable, one non-empty line, 1-280 characters.
    written = target.read_text(encoding="utf-8")
    lines = written.splitlines()
    assert lines == [LINE], f"unexpected entry.txt content: {lines!r}"
    assert 1 <= len(lines[0]) <= 280
    print(f"Wrote {len(LINE)} characters to {target}")


if __name__ == "__main__":
    main()
