# Chapter 13: Second-Order Linear Differential Equations

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- General properties of ODEs: python chapters/chapter_13_second_order_differential_equations/concepts/01_general_odes.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/01_general_odes.py GeneralOdes
- Existence and uniqueness: python chapters/chapter_13_second_order_differential_equations/concepts/02_existence_uniqueness.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/02_existence_uniqueness.py ExistenceUniqueness
- Second-order linear ODEs: python chapters/chapter_13_second_order_differential_equations/concepts/03_second_order_linear.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/03_second_order_linear.py SecondOrderLinear
- Wronskian: python chapters/chapter_13_second_order_differential_equations/concepts/04_wronskian.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/04_wronskian.py Wronskian
- Adjoint operators: python chapters/chapter_13_second_order_differential_equations/concepts/05_adjoint_operators.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/05_adjoint_operators.py AdjointOperators
- Power-series solutions: python chapters/chapter_13_second_order_differential_equations/concepts/06_power_series_solutions.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/06_power_series_solutions.py PowerSeriesSolutions
- Constant coefficients: python chapters/chapter_13_second_order_differential_equations/concepts/07_constant_coefficients.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/07_constant_coefficients.py ConstantCoefficients
- WKB method: python chapters/chapter_13_second_order_differential_equations/concepts/08_wkb_method.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/08_wkb_method.py WkbMethod
- Numerical ODE solutions: python chapters/chapter_13_second_order_differential_equations/concepts/09_numerical_odes.py; manim -pql chapters/chapter_13_second_order_differential_equations/animations/09_numerical_odes.py NumericalOdes

Run numerical tests with: pytest chapters/chapter_13_second_order_differential_equations/tests -q

