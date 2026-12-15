#!/usr/bin/env python3
"""One line, real pain: deploying on a Friday. By hand."""
import os
from pathlib import Path

LINE = (
    "Deploying on Friday is just scheduling your weekend inside "
    "the error logs, with catering."
)


def main():
    assert len(LINE) <= 140
    assert "Friday" in LINE and "error logs" in LINE
    assert LINE.endswith("with catering.")
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
