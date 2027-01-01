# Release and archival procedure

Before the first scholarly release:

1. Run `make validate`, `make compile`, and `pytest` in the project venv.
2. Run the convergence study and flagship capstone.
3. Review `CITATION.cff` and `.zenodo.json`.
4. Create an annotated Git tag such as `v1.0.0`.
5. Create the GitHub release from that tag.
6. Enable the repository in Zenodo and verify the archived DOI.
7. Add the DOI badge and DOI to `CITATION.cff`, README, and the release notes.

Do not attach the source textbook PDF to the release.
