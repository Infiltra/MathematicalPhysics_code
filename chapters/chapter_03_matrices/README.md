# Chapter 3: Matrices - Operator Representations

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Matrices are introduced here as coordinate representations of operators. The examples focus on operations, orthonormal bases, basis changes, determinants, and trace.

## Concepts

- Matrix multiplication and solving a linear system
- Gram-Schmidt orthonormalization
- Coordinates and change of basis
- Determinant as an oriented area scale factor
- Trace and similarity invariance

```bash
python chapters/chapter_03_matrices/concepts/01_matrix_operations.py
python chapters/chapter_03_matrices/concepts/02_orthonormal_basis.py
python chapters/chapter_03_matrices/concepts/03_change_of_basis.py
python chapters/chapter_03_matrices/concepts/04_determinant_area.py
python chapters/chapter_03_matrices/concepts/05_trace_similarity.py
```

```bash
manim -pql chapters/chapter_03_matrices/animations/determinant_area.py DeterminantArea
```

The other concept animations are `matrix_operations.py`, `orthonormal_basis.py`, `change_of_basis.py`, and `trace_similarity.py`, with scene names `MatrixOperations`, `OrthonormalBasis`, `ChangeOfBasis`, and `TraceSimilarity`.

