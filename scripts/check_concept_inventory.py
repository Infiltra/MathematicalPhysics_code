"""Check that every concept has a dedicated animation and chapter test coverage."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    failures = []
    for chapter in sorted((ROOT / "chapters").glob("chapter_*")):
        concepts = list((chapter / "concepts").glob("*.py"))
        animations = list((chapter / "animations").glob("*.py"))
        tests = list((chapter / "tests").glob("test_*.py"))
        if len(concepts) != len(animations):
            failures.append(f"{chapter.name}: concept/animation count mismatch")
        if not tests:
            failures.append(f"{chapter.name}: no tests")
    if failures:
        print("\n".join(failures))
        return 1
    print("All chapters have matching concept and animation counts and test modules.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

