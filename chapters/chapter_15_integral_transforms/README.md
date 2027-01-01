# Chapter 15: Integral Transforms and Differential Equations

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- Integral representation of 2F1: python chapters/chapter_15_integral_transforms/concepts/01_hypergeometric_integral.py; manim -pql chapters/chapter_15_integral_transforms/animations/01_hypergeometric_integral.py HypergeometricIntegral
- Integral representation of 1F1: python chapters/chapter_15_integral_transforms/concepts/02_confluent_integral.py; manim -pql chapters/chapter_15_integral_transforms/animations/02_confluent_integral.py ConfluentIntegral
- Integral representation of Bessel functions: python chapters/chapter_15_integral_transforms/concepts/03_bessel_integral.py; manim -pql chapters/chapter_15_integral_transforms/animations/03_bessel_integral.py BesselIntegral
- Asymptotic Bessel behavior: python chapters/chapter_15_integral_transforms/concepts/04_bessel_asymptotics.py; manim -pql chapters/chapter_15_integral_transforms/animations/04_bessel_asymptotics.py BesselAsymptotics

Run numerical tests with: pytest chapters/chapter_15_integral_transforms/tests -q

