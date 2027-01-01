# Chapter 12: Separation of Variables in Spherical Coordinates

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

This chapter contains standalone concept scripts and one dedicated Manim scene for every listed concept.

## Concepts and animations

- PDEs of mathematical physics: python chapters/chapter_12_spherical_coordinates/concepts/01_pdes_of_mathematical_physics.py; manim -pql chapters/chapter_12_spherical_coordinates/animations/01_pdes_of_mathematical_physics.py PdesOfMathematicalPhysics
- Angular Laplacian: python chapters/chapter_12_spherical_coordinates/concepts/02_angular_laplacian.py; manim -pql chapters/chapter_12_spherical_coordinates/animations/02_angular_laplacian.py AngularLaplacian
- Eigenvalues of L2: python chapters/chapter_12_spherical_coordinates/concepts/03_l2_eigenvalues.py; manim -pql chapters/chapter_12_spherical_coordinates/animations/03_l2_eigenvalues.py L2Eigenvalues
- Spherical harmonics: python chapters/chapter_12_spherical_coordinates/concepts/04_spherical_harmonics.py; manim -pql chapters/chapter_12_spherical_coordinates/animations/04_spherical_harmonics.py SphericalHarmonics

Run numerical tests with: pytest chapters/chapter_12_spherical_coordinates/tests -q

