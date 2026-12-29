"""Compute the kernel, range, rank, and nullity of a linear map."""

import numpy as np


def main():
    matrix = np.array([[1.0, 2.0, 1.0], [2.0, 4.0, 2.0]])
    _, singular_values, vh = np.linalg.svd(matrix)
    rank = np.linalg.matrix_rank(matrix)
    nullity = matrix.shape[1] - rank
    kernel_vector = vh[-1]

    print("T =\n", matrix)
    print("rank(T)    =", rank)
    print("nullity(T) =", nullity)
    print("rank + nullity =", rank + nullity, "= dim(domain)")
    print("one kernel direction:", kernel_vector)
    print("T(kernel direction):", matrix @ kernel_vector)
    print("The columns of T span its range; here they lie on one line.")


if __name__ == "__main__":
    main()

