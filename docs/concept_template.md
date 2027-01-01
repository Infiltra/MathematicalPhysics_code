# Concept template

Each concept should answer four questions:

1. What is the mathematical definition?
2. What is the smallest executable example?
3. What invariant, limiting case, or reference value checks the result?
4. What does the animation make visible that a formula hides?

Recommended structure:

```python
"""Short mathematical statement of the concept."""

import numpy as np


def concept(...):
    """Pure, reusable computation."""
    ...


def main() -> None:
    # Print a named result and an independently checkable reference.
    ...


if __name__ == "__main__":
    main()
```

The matching animation should use the same notation, show the limiting or
geometric idea, and live at the corresponding path in `animations/`.
