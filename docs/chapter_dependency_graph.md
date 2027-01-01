# Chapter dependency graph

```mermaid
flowchart TD
    A["Chapters 0–4: foundations"] --> B["Chapters 5–8: Hilbert spaces and Fourier"]
    B --> C["Chapters 9–15: complex analysis and ODEs"]
    C --> D["Chapters 16–22: operators and Green functions"]
    D --> E["Chapters 23–27: groups, tensors, Lie theory"]
    E --> F["Chapters 28–30: geometry and variations"]
```

The graph is a learning order, not a claim that every theorem has only one
dependency. The capstone examples deliberately cross these boundaries.
