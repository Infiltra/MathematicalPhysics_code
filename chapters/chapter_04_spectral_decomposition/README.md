# Chapter 4: Spectral Decomposition

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter makes eigenvalues and eigenvectors visual and computational. The main example uses real symmetric matrices, where the spectral theorem gives an orthonormal eigenbasis.

## Concepts

- Eigenvalues and eigenvectors
- Spectral decomposition of a symmetric matrix
- Functions of an operator through its eigenvalues
- Polar decomposition from the singular-value decomposition

```bash
python chapters/chapter_04_spectral_decomposition/concepts/01_eigenvalues.py
python chapters/chapter_04_spectral_decomposition/concepts/02_spectral_decomposition.py
python chapters/chapter_04_spectral_decomposition/concepts/03_functions_of_operators.py
python chapters/chapter_04_spectral_decomposition/concepts/04_polar_decomposition.py
```

```bash
manim -pql chapters/chapter_04_spectral_decomposition/animations/eigenvectors.py Eigenvectors
```

The other concept animations are `spectral_decomposition.py`, `functions_of_operators.py`, and `polar_decomposition.py`, with scene names `SpectralDecomposition`, `FunctionsOfOperators`, and `PolarDecomposition`.

