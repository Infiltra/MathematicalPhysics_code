# Chapter 29: Lie Groups and Their Applications

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Every concept has a standalone Python script and a dedicated Manim scene.

## Concepts and animations

- Algebraic symmetries: python chapters/chapter_29_lie_groups_and_differential_equations/concepts/01_algebraic_symmetries.py; manim -pql chapters/chapter_29_lie_groups_and_differential_equations/animations/01_algebraic_symmetries.py AlgebraicSymmetries
- ODE symmetry groups: python chapters/chapter_29_lie_groups_and_differential_equations/concepts/02_ode_symmetry_groups.py; manim -pql chapters/chapter_29_lie_groups_and_differential_equations/animations/02_ode_symmetry_groups.py OdeSymmetryGroups
- Central theorems: python chapters/chapter_29_lie_groups_and_differential_equations/concepts/03_central_theorems.py; manim -pql chapters/chapter_29_lie_groups_and_differential_equations/animations/03_central_theorems.py CentralTheorems
- Known PDE applications: python chapters/chapter_29_lie_groups_and_differential_equations/concepts/04_known_pdes.py; manim -pql chapters/chapter_29_lie_groups_and_differential_equations/animations/04_known_pdes.py KnownPdes
- Known ODE applications: python chapters/chapter_29_lie_groups_and_differential_equations/concepts/05_known_odes.py; manim -pql chapters/chapter_29_lie_groups_and_differential_equations/animations/05_known_odes.py KnownOdes

Run tests with: pytest chapters/chapter_29_lie_groups_and_differential_equations/tests -q

