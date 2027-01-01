# Chapter 14: Complex Analysis of Differential Equations

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- Analytic complex ODEs: python chapters/chapter_14_complex_analysis_of_odes/concepts/01_analytic_complex_odes.py; manim -pql chapters/chapter_14_complex_analysis_of_odes/animations/01_analytic_complex_odes.py AnalyticComplexOdes
- Complex second-order ODEs: python chapters/chapter_14_complex_analysis_of_odes/concepts/02_complex_second_order.py; manim -pql chapters/chapter_14_complex_analysis_of_odes/animations/02_complex_second_order.py ComplexSecondOrder
- Fuchsian equations: python chapters/chapter_14_complex_analysis_of_odes/concepts/03_fuchsian_equations.py; manim -pql chapters/chapter_14_complex_analysis_of_odes/animations/03_fuchsian_equations.py FuchsianEquations
- Hypergeometric function: python chapters/chapter_14_complex_analysis_of_odes/concepts/04_hypergeometric_function.py; manim -pql chapters/chapter_14_complex_analysis_of_odes/animations/04_hypergeometric_function.py HypergeometricFunction
- Confluent hypergeometric function: python chapters/chapter_14_complex_analysis_of_odes/concepts/05_confluent_hypergeometric.py; manim -pql chapters/chapter_14_complex_analysis_of_odes/animations/05_confluent_hypergeometric.py ConfluentHypergeometric

Run numerical tests with: pytest chapters/chapter_14_complex_analysis_of_odes/tests -q

