# Chapter 28: Differential Geometry

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Every concept has a standalone Python script and a dedicated Manim scene.

## Concepts and animations

- Vector fields and curvature: python chapters/chapter_28_differential_geometry/concepts/01_vector_fields_curvature.py; manim -pql chapters/chapter_28_differential_geometry/animations/01_vector_fields_curvature.py VectorFieldsCurvature
- Riemannian manifolds: python chapters/chapter_28_differential_geometry/concepts/02_riemannian_manifolds.py; manim -pql chapters/chapter_28_differential_geometry/animations/02_riemannian_manifolds.py RiemannianManifolds
- Covariant derivative and geodesics: python chapters/chapter_28_differential_geometry/concepts/03_covariant_geodesics.py; manim -pql chapters/chapter_28_differential_geometry/animations/03_covariant_geodesics.py CovariantGeodesics
- Isometries and Killing fields: python chapters/chapter_28_differential_geometry/concepts/04_isometries_killing.py; manim -pql chapters/chapter_28_differential_geometry/animations/04_isometries_killing.py IsometriesKilling
- Geodesic deviation and curvature: python chapters/chapter_28_differential_geometry/concepts/05_geodesic_deviation.py; manim -pql chapters/chapter_28_differential_geometry/animations/05_geodesic_deviation.py GeodesicDeviation
- General relativity: python chapters/chapter_28_differential_geometry/concepts/06_general_relativity.py; manim -pql chapters/chapter_28_differential_geometry/animations/06_general_relativity.py GeneralRelativity

Run tests with: pytest chapters/chapter_28_differential_geometry/tests -q

