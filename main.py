#!/usr/bin/env python3
"""One line from a suitcase after the trip."""
import os
from pathlib import Path

LINE = (
    "You sat on me to shut 23 kilos, wore one hoodie three days, left me "
    "unopened by the door a week. Four fridge magnets live here rent-free."
)


# Gate: one line, 1-160 chars, no BOM, no edge whitespace.
def main() -> None:
    line = LINE
    assert "\n" not in line and "\r" not in line, "must be one line"
    assert 1 <= len(line) <= 160, f"length {len(line)} outside 1-160"
    assert line == line.strip(), "no edge whitespace"
    assert not line.startswith("\ufeff"), "no BOM"
    assert line.strip(), "not only whitespace"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
