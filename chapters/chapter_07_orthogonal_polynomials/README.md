# Chapter 7: Classical Orthogonal Polynomials

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

The scripts build Legendre polynomials from recurrence relations, verify orthogonality, and approximate a function with a Legendre expansion.

```bash
python chapters/chapter_07_orthogonal_polynomials/concepts/01_legendre_recurrence.py
python chapters/chapter_07_orthogonal_polynomials/concepts/02_legendre_orthogonality.py
python chapters/chapter_07_orthogonal_polynomials/concepts/03_legendre_expansion.py
manim -pql chapters/chapter_07_orthogonal_polynomials/animations/legendre_polynomials.py LegendrePolynomials
```

The other concept animations are `legendre_orthogonality.py` and `legendre_expansion.py`, with scene names `LegendreOrthogonality` and `LegendreExpansion`.

