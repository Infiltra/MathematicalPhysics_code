# Mathematical Physics Code

An executable, visual companion to *Mathematical Physics: A Modern Introduction to Its Foundations* by Sadri Hassani.

<p align="center">
  <img src="assets/mathematical-physics-code-logo.png" alt="Mathematical Physics Code logo" width="420">
</p>

<p align="center"><em>Mathematical structure made executable, testable, and visual.</em></p>

The objective of this project is to study the book chapter by chapter and translate its mathematical ideas into working Python code, numerical experiments, interactive visualizations, and carefully designed mathematical animations inspired by the clarity and visual intuition of 3Blue1Brown.

## Project goals

- Build intuition before introducing heavy formalism.
- Implement important definitions, theorems, operators, and algorithms in Python.
- Animate geometric, algebraic, analytical, and physical relationships with Manim.
- Validate numerical implementations with automated tests.
- Keep the code reproducible, readable, and useful for self-study.
- Connect topics across chapters instead of treating them as isolated formulas.
- Build capstone studies that connect spectral methods, Green functions, geometry, and variational physics.
- Provide exercises, interactive parameter labs, convergence studies, and a citable scholarly release.

## Book coverage

The book contains 31 numbered chapters, from Chapter 0 through Chapter 30, organized into eight major parts:

| Part | Topic | Chapters |
|---|---|---|
| 0 | Mathematical Preliminaries | 0 |
| I | Finite-Dimensional Vector Spaces | 1–4 |
| II | Infinite-Dimensional Vector Spaces | 5–8 |
| III | Complex Analysis | 9–11 |
| IV | Differential Equations | 12–15 |
| V | Operators on Hilbert Spaces | 16–19 |
| VI | Green’s Functions | 20–22 |
| VII | Groups and Manifolds | 23–26 |
| VIII | Lie Groups and Their Applications | 27–30 |

## Repository layout

```text
MathematicalPhysics/
├── chapters/       # Chapter-by-chapter implementations and explanations
├── capstones/      # Multi-chapter physical and mathematical studies
├── exercises/      # Problems, hints, and solution targets
├── interactive/    # Optional parameter-exploration labs
├── gallery/        # Curated results and rendered-output index
├── assets/         # Project branding and visual assets
├── animations/     # Manim scenes and shared animation utilities
├── notebooks/      # Exploratory notebooks and worked computational examples
├── src/            # Reusable mathematical Python modules
├── tests/          # Unit and numerical validation tests
├── docs/           # Project notes, learning roadmap, and design decisions
├── scripts/        # Reproducible setup, rendering, and validation helpers
├── pyproject.toml  # Python project and tool configuration
├── Makefile        # Common validation and test commands
├── CONTRIBUTING.md # Contribution and concept-completion rules
├── CITATION.cff    # Citation metadata
├── NOTICE          # Copyright and required attribution
├── LICENSE-CODE    # GPL-3.0-or-later scope notice
├── LICENSE-CONTENT # CC BY-NC-SA 4.0 scope notice
├── DEPENDENCIES.md # Third-party dependency notices
├── TRADEMARKS.md   # Project identity guidance
└── README.md
```

Each chapter will gradually contain:

```text
chapter_XX_topic/
├── README.md
├── concepts/       # Focused implementations
├── animations/     # Chapter-specific Manim scenes
├── notebooks/      # Exploratory material
└── tests/          # Chapter-specific validation
```

## Technology stack

- Python 3.11+
- NumPy and SciPy for numerical work
- SymPy for symbolic mathematics
- Matplotlib for conventional scientific plots
- Manim Community Edition for mathematical animations
- Jupyter for interactive exploration
- Pytest for verification

## Development principles

1. Mathematical definitions are stated clearly before implementation.
2. Every significant numerical result should have a test or an independently checkable reference.
3. Animations should explain structure and intuition, not merely decorate equations.
4. Every concept implementation must have a matching dedicated Manim animation entry point.
5. A concept is not complete until its code, animation, documentation, and validation test are present.
6. Code should remain understandable to a physics or engineering student learning the topic.
7. The book’s text and PDF will not be redistributed in this repository. Explanations, code, and visual material will be original work based on the concepts studied.

## Getting started

Create the dedicated virtual environment described in [`docs/venv_setup.md`](docs/venv_setup.md):

```bash
sudo apt update
sudo apt install -y build-essential python3-dev pkg-config libcairo2-dev libpango1.0-dev

mkdir -p ~/venvs
python3 -m venv ~/venvs/mathematicalphysics
source ~/venvs/mathematicalphysics/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pytest manim
```

Run the test suite:

```bash
pytest
```

Validate chapter coverage and compile all source files:

```bash
make validate
make compile
```

Render a Manim scene:

```bash
manim -pql chapters/chapter_01_vectors_and_transformations/animations/vector_addition.py VectorAddition
```

## Current status

Chapters 0-30 are now represented as an executable computational companion: mathematical preliminaries, vectors and transformations, analysis, differential equations, operators, Green's functions, groups, tensors, geometry, Lie theory, and variational mechanics.

See [`docs/roadmap.md`](docs/roadmap.md) for the distinction between structural coverage and the deeper mathematical implementation pass still required for the later chapters.

See [`docs/chapter_progress.md`](docs/chapter_progress.md) for the current chapter coverage and maturity assessment.

## Research and learning extensions

The project is designed as a study artifact rather than a collection of
isolated scripts. Start with the [notation and theorem index](docs/notation_and_theorem_index.md),
then explore the [chapter dependency graph](docs/chapter_dependency_graph.md),
the [exercise tracks](exercises/README.md), and the [capstone studies](capstones/README.md).

The [interactive parameter lab](interactive/README.md),
[convergence study](scripts/convergence_study.py), and
[results gallery](gallery/README.md) connect the equations to experiments and
visual intuition.

## License and attribution

This repository uses a dual-license model:

- Original Python source code is licensed under [GPL-3.0-or-later](LICENSE-CODE).
- Documentation, notebooks, diagrams, and Manim animation content are licensed
  under [CC BY-NC-SA 4.0](LICENSE-CONTENT).
- Third-party dependencies remain under their own upstream licenses; see
  [DEPENDENCIES.md](DEPENDENCIES.md).

If you use this project in software, research, teaching material,
presentations, or a derivative project, preserve the applicable notices and
cite the repository using [CITATION.cff](CITATION.cff). See
[docs/citation.md](docs/citation.md) and [docs/licensing.md](docs/licensing.md)
for the recommended attribution.

The source book is copyrighted by its publisher and is not licensed or
redistributed by this repository.

