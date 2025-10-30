import numpy as np

def solve_quadratic_equations(a,b,c):
    disc = b*b-4*a*c

    if disc < 0 and np.isclose(disc, 0):
        disc = 0
    assert disc >= 0, "Intersection with arena has no solution for this position and velocity"
    x1 = (-b+np.sqrt(disc))/(2*a)
    x2 = (-b-np.sqrt(disc))/(2*a)
    #print("The roots of the equation are:", x1, x2)
    return x1, x2
