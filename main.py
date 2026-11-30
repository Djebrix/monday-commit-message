#!/usr/bin/env python3
"""Write the Monday Morning Commit Message entry to /output/entry.txt.

Stdlib only. Deterministic: the output is a single fixed line.
"""

import os

LINE = "fix: Friday's 5pm 'temporary' hotfix met Monday morning traffic and quit on the spot"
MAX_CHARS = 200


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, must be 1..{MAX_CHARS}"
    )
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE == LINE.strip(), "entry must not have leading/trailing whitespace"
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    with open(out_path, "rb") as f:
        assert f.read() == LINE.encode("utf-8"), "written bytes differ from LINE"


if __name__ == "__main__":
    main()
