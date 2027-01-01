# Chapter 18: Sturm-Liouville Systems: Formalism

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- Compact resolvent: python chapters/chapter_18_sturm_liouville_formalism/concepts/01_compact_resolvent.py; manim -pql chapters/chapter_18_sturm_liouville_formalism/animations/01_compact_resolvent.py CompactResolvent
- Sturm-Liouville systems: python chapters/chapter_18_sturm_liouville_formalism/concepts/02_sturm_liouville_systems.py; manim -pql chapters/chapter_18_sturm_liouville_formalism/animations/02_sturm_liouville_systems.py SturmLiouvilleSystems
- Sturm-Liouville properties: python chapters/chapter_18_sturm_liouville_formalism/concepts/03_sturm_liouville_properties.py; manim -pql chapters/chapter_18_sturm_liouville_formalism/animations/03_sturm_liouville_properties.py SturmLiouvilleProperties

Run numerical tests with: pytest chapters/chapter_18_sturm_liouville_formalism/tests -q

