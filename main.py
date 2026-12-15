#!/usr/bin/env python3
"""One line, real pain: deploying on a Friday."""
import os
from pathlib import Path

deploy_line = 'Deploying on Friday is just scheduling your weekend inside the error logs, with catering.'
assert len(deploy_line) <= 140, '140 character cap'
assert 'Friday' in deploy_line, 'on subject'
assert 'error logs' in deploy_line, 'real pain'
assert "\n" not in deploy_line, "single line only"
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(deploy_line + "\n", encoding="utf-8")
print(deploy_line)
# Revised: checked output shape before entry.
