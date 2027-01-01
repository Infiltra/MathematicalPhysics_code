# Chapter 25: Algebra of Tensors

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Every concept has a standalone Python script and a dedicated Manim scene.

## Concepts and animations

- Multilinear mappings: python chapters/chapter_25_algebra_of_tensors/concepts/01_multilinear_mappings.py; manim -pql chapters/chapter_25_algebra_of_tensors/animations/01_multilinear_mappings.py MultilinearMappings
- Tensor symmetries: python chapters/chapter_25_algebra_of_tensors/concepts/02_tensor_symmetries.py; manim -pql chapters/chapter_25_algebra_of_tensors/animations/02_tensor_symmetries.py TensorSymmetries
- Exterior algebra: python chapters/chapter_25_algebra_of_tensors/concepts/03_exterior_algebra.py; manim -pql chapters/chapter_25_algebra_of_tensors/animations/03_exterior_algebra.py ExteriorAlgebra
- Inner product revisited: python chapters/chapter_25_algebra_of_tensors/concepts/04_inner_product_revisited.py; manim -pql chapters/chapter_25_algebra_of_tensors/animations/04_inner_product_revisited.py InnerProductRevisited
- Hodge star operator: python chapters/chapter_25_algebra_of_tensors/concepts/05_hodge_star.py; manim -pql chapters/chapter_25_algebra_of_tensors/animations/05_hodge_star.py HodgeStar

Run tests with: pytest chapters/chapter_25_algebra_of_tensors/tests -q

