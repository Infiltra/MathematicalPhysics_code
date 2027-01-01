# Chapter 26: Analysis of Tensors

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Every concept has a standalone Python script and a dedicated Manim scene.

## Concepts and animations

- Differentiable manifolds: python chapters/chapter_26_analysis_of_tensors/concepts/01_differentiable_manifolds.py; manim -pql chapters/chapter_26_analysis_of_tensors/animations/01_differentiable_manifolds.py DifferentiableManifolds
- Curves and tangent vectors: python chapters/chapter_26_analysis_of_tensors/concepts/02_curves_tangent_vectors.py; manim -pql chapters/chapter_26_analysis_of_tensors/animations/02_curves_tangent_vectors.py CurvesTangentVectors
- Differential of a map: python chapters/chapter_26_analysis_of_tensors/concepts/03_differential_map.py; manim -pql chapters/chapter_26_analysis_of_tensors/animations/03_differential_map.py DifferentialMap
- Tensor fields: python chapters/chapter_26_analysis_of_tensors/concepts/04_tensor_fields.py; manim -pql chapters/chapter_26_analysis_of_tensors/animations/04_tensor_fields.py TensorFields
- Exterior calculus: python chapters/chapter_26_analysis_of_tensors/concepts/05_exterior_calculus.py; manim -pql chapters/chapter_26_analysis_of_tensors/animations/05_exterior_calculus.py ExteriorCalculus
- Symplectic geometry: python chapters/chapter_26_analysis_of_tensors/concepts/06_symplectic_geometry.py; manim -pql chapters/chapter_26_analysis_of_tensors/animations/06_symplectic_geometry.py SymplecticGeometry

Run tests with: pytest chapters/chapter_26_analysis_of_tensors/tests -q

