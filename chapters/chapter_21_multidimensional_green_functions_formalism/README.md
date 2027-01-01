# Chapter 21: Multidimensional Green's Functions: Formalism

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Every concept has a standalone Python script and a dedicated Manim scene.

## Concepts and animations

- PDE properties: python chapters/chapter_21_multidimensional_green_functions_formalism/concepts/01_pde_properties.py; manim -pql chapters/chapter_21_multidimensional_green_functions_formalism/animations/01_pde_properties.py PdeProperties
- Multidimensional delta functions: python chapters/chapter_21_multidimensional_green_functions_formalism/concepts/02_multidimensional_delta.py; manim -pql chapters/chapter_21_multidimensional_green_functions_formalism/animations/02_multidimensional_delta.py MultidimensionalDelta
- Formal development: python chapters/chapter_21_multidimensional_green_functions_formalism/concepts/03_formal_development.py; manim -pql chapters/chapter_21_multidimensional_green_functions_formalism/animations/03_formal_development.py FormalDevelopment
- Integral equations and Green functions: python chapters/chapter_21_multidimensional_green_functions_formalism/concepts/04_integral_equations_gf.py; manim -pql chapters/chapter_21_multidimensional_green_functions_formalism/animations/04_integral_equations_gf.py IntegralEquationsGf
- Perturbation theory: python chapters/chapter_21_multidimensional_green_functions_formalism/concepts/05_perturbation_theory.py; manim -pql chapters/chapter_21_multidimensional_green_functions_formalism/animations/05_perturbation_theory.py PerturbationTheory

Run tests with: pytest chapters/chapter_21_multidimensional_green_functions_formalism/tests -q

