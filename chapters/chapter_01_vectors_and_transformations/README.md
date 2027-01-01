# Chapter 1: Vectors and Transformations

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter turns the first chapter of the book into small, executable demonstrations. Each concept is a standalone Python file so it can be run directly without learning a large project framework.

## Concepts covered

1. Vector addition, scalar multiplication, and the parallelogram rule
2. Linear combinations, span, and dependence on a chosen basis
3. Linear independence and coordinates in a basis
4. Inner products, lengths, angles, and orthogonal projection
5. Linear transformations as matrices acting on vectors
6. Kernel, range, rank, and nullity
7. A first algebra example: the commutator of matrices

## Installation

From the project root, install the basic dependencies:

```bash
sudo apt update
sudo apt install -y build-essential python3-dev pkg-config libcairo2-dev libpango1.0-dev

python3 -m venv ~/venvs/mathematicalphysics
source ~/venvs/mathematicalphysics/bin/activate
python -m pip install -r requirements.txt
```

The concept scripts require only NumPy and Matplotlib. Install Manim separately when you want to render the animations:

```bash
python -m pip install manim
```

## Run a concept

```bash
python chapters/chapter_01_vectors_and_transformations/concepts/01_vector_operations.py
python chapters/chapter_01_vectors_and_transformations/concepts/02_linear_combinations.py
python chapters/chapter_01_vectors_and_transformations/concepts/03_independence_and_basis.py
python chapters/chapter_01_vectors_and_transformations/concepts/04_inner_product_projection.py
python chapters/chapter_01_vectors_and_transformations/concepts/05_linear_transformations.py
python chapters/chapter_01_vectors_and_transformations/concepts/06_kernel_and_range.py
python chapters/chapter_01_vectors_and_transformations/concepts/07_matrix_commutator.py
```

Each script prints the central result and opens a plot when a visualization is useful. Close the plot window to let the script finish.

Run the automated checks after installing the development tools:

```bash
python -m pip install pytest
pytest chapters/chapter_01_vectors_and_transformations/tests -q
```

## Run an animation

```bash
manim -pql chapters/chapter_01_vectors_and_transformations/animations/vector_addition.py VectorAddition
manim -pql chapters/chapter_01_vectors_and_transformations/animations/linear_transformation.py LinearTransformation
```

Use `-pm` or `-pqh` instead of `-pql` for higher-quality output.

All concept animations:

```bash
manim -pql chapters/chapter_01_vectors_and_transformations/animations/vector_addition.py VectorAddition
manim -pql chapters/chapter_01_vectors_and_transformations/animations/linear_transformations.py LinearTransformations
manim -pql chapters/chapter_01_vectors_and_transformations/animations/independence_and_basis.py IndependenceAndBasis
manim -pql chapters/chapter_01_vectors_and_transformations/animations/inner_product_projection.py InnerProductProjection
manim -pql chapters/chapter_01_vectors_and_transformations/animations/kernel_and_range.py KernelAndRange
manim -pql chapters/chapter_01_vectors_and_transformations/animations/matrix_commutator.py MatrixCommutator
```

## Learning order

Run the scripts in numerical order. The first four establish the geometry of vectors and inner products. The matrix transformation and kernel/range examples then show how the same ideas become useful tools for studying linear maps.

