# Contributing

This repository is an executable study companion to a mathematical-physics textbook. Contributions should improve understanding, correctness, reproducibility, or visual explanation.

## Concept completeness

Every concept must include:

1. A standalone Python implementation.
2. A dedicated Manim scene.
3. A chapter README entry with exact run commands.
4. A validation test for the mathematical or numerical claim.

Do not add a generic placeholder scene or a script that merely prints a formula. The implementation should demonstrate the concept with a computation, plot, geometric construction, or numerical experiment.

## Local checks

From the repository root:

```bash
make validate
make compile
make test
```

Rendered Manim output belongs in the ignored `media/` directory and must not be committed.

## Style

- Prefer one concept per file.
- Keep scripts directly executable with `python path/to/script.py`.
- Keep dependencies explicit and documented.
- Use original explanations and visualizations; do not copy the book’s text or figures.
- Add a short note to the relevant chapter README when introducing a new concept.

