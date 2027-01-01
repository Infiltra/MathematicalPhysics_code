"""Hodge star on oriented Euclidean R3: *dx = dy wedge dz."""
import numpy as np

def hodge_star_one_form(form):
    a, b, c = form
    return np.array([0., 0., 0., a, b, c])

def main():
    form = np.array([1., 2., 3.])
    print("Coefficients of *(dx,dy,dz) basis 2-forms:", hodge_star_one_form(form))
    print("In three dimensions, star maps 1-forms to 2-forms.")

if __name__ == "__main__":
    main()
