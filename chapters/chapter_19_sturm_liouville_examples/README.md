# Chapter 19: Sturm-Liouville Systems: Examples

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- Eigenfunction expansions: python chapters/chapter_19_sturm_liouville_examples/concepts/01_eigenfunction_expansions.py; manim -pql chapters/chapter_19_sturm_liouville_examples/animations/01_eigenfunction_expansions.py EigenfunctionExpansions
- Cartesian separation: python chapters/chapter_19_sturm_liouville_examples/concepts/02_cartesian_separation.py; manim -pql chapters/chapter_19_sturm_liouville_examples/animations/02_cartesian_separation.py CartesianSeparation
- Cylindrical separation: python chapters/chapter_19_sturm_liouville_examples/concepts/03_cylindrical_separation.py; manim -pql chapters/chapter_19_sturm_liouville_examples/animations/03_cylindrical_separation.py CylindricalSeparation
- Spherical separation: python chapters/chapter_19_sturm_liouville_examples/concepts/04_spherical_separation.py; manim -pql chapters/chapter_19_sturm_liouville_examples/animations/04_spherical_separation.py SphericalSeparation

Run numerical tests with: pytest chapters/chapter_19_sturm_liouville_examples/tests -q

