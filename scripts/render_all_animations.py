"""Render every chapter animation with Manim.

Examples:
    python scripts/render_all_animations.py --dry-run
    python scripts/render_all_animations.py --chapter 13 --quality l
    python scripts/render_all_animations.py --quality m
"""

from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def scenes() -> list[tuple[Path, str]]:
    result = []
    for path in sorted((ROOT / "chapters").glob("chapter_*/animations/*.py")):
        source = path.read_text(encoding="utf-8")
        for line in source.splitlines():
            if line.startswith("class ") and "(Scene)" in line:
                result.append((path, line.split()[1].split("(")[0]))
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--chapter", type=int, help="render only one chapter")
    parser.add_argument("--quality", choices=["l", "m", "h", "p"], default="l")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    selected = scenes()
    if args.chapter is not None:
        selected = [(p, s) for p, s in selected if f"chapter_{args.chapter:02d}_" in str(p)]

    if not selected:
        print("No scenes selected", file=sys.stderr)
        return 1

    for path, scene in selected:
        command = ["manim", f"-p q{args.quality}".replace(" ", ""), str(path), scene]
        print("$", " ".join(command))
        if not args.dry_run:
            subprocess.run(command, cwd=ROOT, check=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

