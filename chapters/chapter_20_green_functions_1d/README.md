# Chapter 20: Green's Functions in One Dimension

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- Calculation of Green's functions: python chapters/chapter_20_green_functions_1d/concepts/01_calculation.py; manim -pql chapters/chapter_20_green_functions_1d/animations/01_calculation.py Calculation
- Formal considerations: python chapters/chapter_20_green_functions_1d/concepts/02_formal_considerations.py; manim -pql chapters/chapter_20_green_functions_1d/animations/02_formal_considerations.py FormalConsiderations
- Green functions for ODEs: python chapters/chapter_20_green_functions_1d/concepts/03_green_functions_odes.py; manim -pql chapters/chapter_20_green_functions_1d/animations/03_green_functions_odes.py GreenFunctionsOdes
- Eigenfunction expansion of Green functions: python chapters/chapter_20_green_functions_1d/concepts/04_eigenfunction_expansion.py; manim -pql chapters/chapter_20_green_functions_1d/animations/04_eigenfunction_expansion.py EigenfunctionExpansion

Run numerical tests with: pytest chapters/chapter_20_green_functions_1d/tests -q

