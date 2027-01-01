# Chapter 30: Calculus of Variations, Symmetries, and Conservation Laws

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Every concept has a standalone Python script and a dedicated Manim scene.

## Concepts and animations

- Calculus of variations: python chapters/chapter_30_calculus_of_variations/concepts/01_calculus_variations.py; manim -pql chapters/chapter_30_calculus_of_variations/animations/01_calculus_variations.py CalculusVariations
- Variational symmetry groups: python chapters/chapter_30_calculus_of_variations/concepts/02_variational_symmetry_groups.py; manim -pql chapters/chapter_30_calculus_of_variations/animations/02_variational_symmetry_groups.py VariationalSymmetryGroups
- Noether theorem: python chapters/chapter_30_calculus_of_variations/concepts/03_noether_theorem.py; manim -pql chapters/chapter_30_calculus_of_variations/animations/03_noether_theorem.py NoetherTheorem
- Classical field theory: python chapters/chapter_30_calculus_of_variations/concepts/04_classical_field_theory.py; manim -pql chapters/chapter_30_calculus_of_variations/animations/04_classical_field_theory.py ClassicalFieldTheory

Run tests with: pytest chapters/chapter_30_calculus_of_variations/tests -q

