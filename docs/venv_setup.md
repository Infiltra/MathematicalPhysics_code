# Project virtual environment

This project uses a dedicated virtual environment outside the repository:

```text
/home/neverville/venvs/mathematicalphysics
```

## Create it once

```bash
mkdir -p /home/neverville/venvs
python3 -m venv /home/neverville/venvs/mathematicalphysics
source /home/neverville/venvs/mathematicalphysics/bin/activate
python -m pip install --upgrade pip
python -m pip install -r /home/neverville/MathematicalPhysics/requirements.txt
python -m pip install pytest
```

Install Manim only when rendering animations:

```bash
python -m pip install manim
```

## Use it for this project

Every new terminal session needs activation:

```bash
source /home/neverville/venvs/mathematicalphysics/bin/activate
cd /home/neverville/MathematicalPhysics
```

Check that the correct interpreter is active:

```bash
which python
python --version
```

The first command should print a path inside `/home/neverville/venvs/mathematicalphysics/`.

## Run Chapter 1 checks

```bash
pytest chapters/chapter_01_vectors_and_transformations/tests -q
```

## Run a concept or animation

```bash
python chapters/chapter_01_vectors_and_transformations/concepts/01_vector_operations.py
manim -pql chapters/chapter_01_vectors_and_transformations/animations/vector_addition.py VectorAddition
```

## Recreate the environment

If the environment becomes damaged, remove only this project environment and recreate it:

```bash
rm -rf /home/neverville/venvs/mathematicalphysics
python3 -m venv /home/neverville/venvs/mathematicalphysics
source /home/neverville/venvs/mathematicalphysics/bin/activate
python -m pip install -r /home/neverville/MathematicalPhysics/requirements.txt
python -m pip install pytest manim
```

