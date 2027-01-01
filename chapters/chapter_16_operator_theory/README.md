# Chapter 16: An Introduction to Operator Theory

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- Integral and differential operators: python chapters/chapter_16_operator_theory/concepts/01_integral_differential_operators.py; manim -pql chapters/chapter_16_operator_theory/animations/01_integral_differential_operators.py IntegralDifferentialOperators
- Bounded operators: python chapters/chapter_16_operator_theory/concepts/02_bounded_operators.py; manim -pql chapters/chapter_16_operator_theory/animations/02_bounded_operators.py BoundedOperators
- Spectra of operators: python chapters/chapter_16_operator_theory/concepts/03_operator_spectra.py; manim -pql chapters/chapter_16_operator_theory/animations/03_operator_spectra.py OperatorSpectra
- Compact sets: python chapters/chapter_16_operator_theory/concepts/04_compact_sets.py; manim -pql chapters/chapter_16_operator_theory/animations/04_compact_sets.py CompactSets
- Compact operators: python chapters/chapter_16_operator_theory/concepts/05_compact_operators.py; manim -pql chapters/chapter_16_operator_theory/animations/05_compact_operators.py CompactOperators
- Spectrum of compact operators: python chapters/chapter_16_operator_theory/concepts/06_compact_operator_spectrum.py; manim -pql chapters/chapter_16_operator_theory/animations/06_compact_operator_spectrum.py CompactOperatorSpectrum
- Spectral theorem for compact operators: python chapters/chapter_16_operator_theory/concepts/07_compact_spectral_theorem.py; manim -pql chapters/chapter_16_operator_theory/animations/07_compact_spectral_theorem.py CompactSpectralTheorem
- Resolvents: python chapters/chapter_16_operator_theory/concepts/08_resolvents.py; manim -pql chapters/chapter_16_operator_theory/animations/08_resolvents.py Resolvents

Run numerical tests with: pytest chapters/chapter_16_operator_theory/tests -q

