# Chapter 11: Advanced Complex Analysis

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- Meromorphic functions: python chapters/chapter_11_advanced_complex_analysis/concepts/01_meromorphic_functions.py; manim -pql chapters/chapter_11_advanced_complex_analysis/animations/01_meromorphic_functions.py MeromorphicFunctions
- Multivalued functions: python chapters/chapter_11_advanced_complex_analysis/concepts/02_multivalued_functions.py; manim -pql chapters/chapter_11_advanced_complex_analysis/animations/02_multivalued_functions.py MultivaluedFunctions
- Analytic continuation: python chapters/chapter_11_advanced_complex_analysis/concepts/03_analytic_continuation.py; manim -pql chapters/chapter_11_advanced_complex_analysis/animations/03_analytic_continuation.py AnalyticContinuation
- Gamma and Beta functions: python chapters/chapter_11_advanced_complex_analysis/concepts/04_gamma_beta_functions.py; manim -pql chapters/chapter_11_advanced_complex_analysis/animations/04_gamma_beta_functions.py GammaBetaFunctions
- Method of steepest descent: python chapters/chapter_11_advanced_complex_analysis/concepts/05_steepest_descent.py; manim -pql chapters/chapter_11_advanced_complex_analysis/animations/05_steepest_descent.py SteepestDescent

Run numerical tests with: pytest chapters/chapter_11_advanced_complex_analysis/tests -q

