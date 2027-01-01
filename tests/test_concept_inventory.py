from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def test_every_concept_module_has_main():
    concept_files = sorted((ROOT / "chapters").glob("chapter_*/concepts/*.py"))
    assert len(concept_files) == 145
    for path in concept_files:
        source = path.read_text(encoding="utf-8")
        assert "def main(" in source, path


def test_concept_and_animation_counts_match_per_chapter():
    for chapter in sorted((ROOT / "chapters").glob("chapter_*")):
        concepts = list((chapter / "concepts").glob("*.py"))
        animations = list((chapter / "animations").glob("*.py"))
        assert len(concepts) == len(animations), chapter
