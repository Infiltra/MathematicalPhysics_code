# Chapter 2: Operator Algebra

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter treats linear transformations as objects that can be added, multiplied by composition, inverted, and evaluated through polynomials.

## Concepts

- Composition and non-commutativity of operators
- Polynomials and powers of a rotation operator
- Hermitian and unitary operators
- Projection operators
- A simple numerical iteration operator

Run from the project root:

```bash
python chapters/chapter_02_operator_algebra/concepts/01_composition.py
python chapters/chapter_02_operator_algebra/concepts/02_operator_polynomials.py
python chapters/chapter_02_operator_algebra/concepts/03_hermitian_unitary.py
python chapters/chapter_02_operator_algebra/concepts/04_projection_operators.py
python chapters/chapter_02_operator_algebra/concepts/05_numerical_iteration.py
```

Render the animation:

```bash
manim -pql chapters/chapter_02_operator_algebra/animations/operator_composition.py OperatorComposition
```

The remaining concept animations are `operator_polynomials.py`, `hermitian_unitary.py`, `projection_operators.py`, and `numerical_iteration.py`, with scene names `OperatorPolynomials`, `HermitianUnitary`, `ProjectionOperators`, and `NumericalIteration`.

