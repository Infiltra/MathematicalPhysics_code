"""One-parameter flow of the autonomous ODE y'=y."""
import numpy as np

def flow(initial, time):
    return initial * np.exp(time)

def main():
    composition_error = abs(flow(flow(2.0, 0.3), 0.7) - flow(2.0, 1.0))
    print("Flow composition error:", composition_error)
    print("The flow parameter forms the additive group of time translations.")

if __name__ == "__main__":
    main()
