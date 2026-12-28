#!/usr/bin/env python3
"""Create a studio run folder from templates."""

from __future__ import annotations

import shutil
import sys
from datetime import datetime
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = SKILL_ROOT / "templates"
FILES = ["brief.md", "transcript.md", "sources.md"]


def main() -> int:
    slug = sys.argv[1] if len(sys.argv) > 1 else "run"
    run_id = datetime.now().strftime("%Y%m%d-%H%M-") + slug
    run_dir = Path("studio") / "runs" / run_id
    run_dir.mkdir(parents=True, exist_ok=False)

    for name in FILES:
        shutil.copyfile(TEMPLATES / name, run_dir / name)

    (run_dir / "decisions.md").write_text("# Decisions\n\n", encoding="utf-8")
    print(run_dir.as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
