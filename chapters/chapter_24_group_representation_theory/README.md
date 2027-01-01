# Chapter 24: Group Representation Theory

## Source acknowledgement

This chapter is an independent educational implementation inspired by the corresponding concepts in Sadri Hassani, *Mathematical Physics: A Modern Introduction to Its Foundations* (Springer, 1999). The explanations, Python code, numerical experiments, and animations in this repository are original project material. The book's text and PDF are not reproduced or redistributed here. Please cite both the book and this repository when using this chapter in academic or educational work.

Every concept has a standalone Python script and a dedicated Manim scene.

## Concepts and animations

- Definitions and examples: python chapters/chapter_24_group_representation_theory/concepts/01_definitions_examples.py; manim -pql chapters/chapter_24_group_representation_theory/animations/01_definitions_examples.py DefinitionsExamples
- Orthogonality properties: python chapters/chapter_24_group_representation_theory/concepts/02_orthogonality.py; manim -pql chapters/chapter_24_group_representation_theory/animations/02_orthogonality.py Orthogonality
- Analysis of representations: python chapters/chapter_24_group_representation_theory/concepts/03_analysis_representations.py; manim -pql chapters/chapter_24_group_representation_theory/animations/03_analysis_representations.py AnalysisRepresentations
- Group algebra: python chapters/chapter_24_group_representation_theory/concepts/04_group_algebra.py; manim -pql chapters/chapter_24_group_representation_theory/animations/04_group_algebra.py GroupAlgebra
- Subgroup characters: python chapters/chapter_24_group_representation_theory/concepts/05_subgroup_characters.py; manim -pql chapters/chapter_24_group_representation_theory/animations/05_subgroup_characters.py SubgroupCharacters
- Irreducible basis functions: python chapters/chapter_24_group_representation_theory/concepts/06_irreducible_basis.py; manim -pql chapters/chapter_24_group_representation_theory/animations/06_irreducible_basis.py IrreducibleBasis
- Tensor product of representations: python chapters/chapter_24_group_representation_theory/concepts/07_tensor_product_rep.py; manim -pql chapters/chapter_24_group_representation_theory/animations/07_tensor_product_rep.py TensorProductRep
- Symmetric group representations: python chapters/chapter_24_group_representation_theory/concepts/08_symmetric_group_rep.py; manim -pql chapters/chapter_24_group_representation_theory/animations/08_symmetric_group_rep.py SymmetricGroupRep

Run tests with: pytest chapters/chapter_24_group_representation_theory/tests -q

