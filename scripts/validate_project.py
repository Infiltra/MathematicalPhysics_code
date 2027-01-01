"""Validate the repository's chapter and concept structure."""

from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "chapters"


def main() -> int:
    total_concepts = 0
    total_animations = 0
    failures: list[str] = []

    chapter_dirs = sorted(CHAPTERS.glob("chapter_*"))
    if len(chapter_dirs) != 31:
        failures.append(f"expected 31 chapter directories, found {len(chapter_dirs)}")

    for chapter in chapter_dirs:
        concepts = sorted((chapter / "concepts").glob("*.py"))
        animations = sorted((chapter / "animations").glob("*.py"))
        tests = sorted((chapter / "tests").glob("test_*.py"))
        total_concepts += len(concepts)
        total_animations += len(animations)

        if len(concepts) != len(animations):
            failures.append(
                f"{chapter.name}: {len(concepts)} concepts but {len(animations)} animations"
            )
        if not (chapter / "README.md").exists():
            failures.append(f"{chapter.name}: missing README.md")
        if not tests:
            failures.append(f"{chapter.name}: missing tests")

        if not (chapter / "concepts").exists():
            failures.append(f"{chapter.name}: missing concepts directory")
        if not (chapter / "animations").exists():
            failures.append(f"{chapter.name}: missing animations directory")

    print(f"Chapters: {len(chapter_dirs)}")
    print(f"Concepts: {total_concepts}")
    print(f"Animations: {total_animations}")

    if failures:
        print("Validation failures:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print("Project structure is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

