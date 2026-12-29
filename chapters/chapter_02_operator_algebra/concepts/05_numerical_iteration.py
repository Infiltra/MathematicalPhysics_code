"""Use an operator repeatedly to illustrate convergence of an iteration."""

import numpy as np
import matplotlib.pyplot as plt


def main():
    operator = np.array([[0.8, 0.1], [0.0, 0.5]])
    state = np.array([4.0, 3.0])
    history = [state.copy()]
    for _ in range(20):
        state = operator @ state
        history.append(state.copy())
    history = np.array(history)
    print("Final state after 20 iterations:", state)

    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(history[:, 0], label="first component")
    ax.plot(history[:, 1], label="second component")
    ax.set_xlabel("iteration")
    ax.set_ylabel("component value")
    ax.set_title("Repeated application of an operator")
    ax.grid(alpha=0.25)
    ax.legend()
    plt.show()


if __name__ == "__main__":
    main()

