import numpy as np


def ellipsoid_inertia(mass, a, b, c):
    # a, b and c are the semi-axes of the ellipsoid
    # along the x, y and z axes, respectively.

    # Compute the three principal moments of inertia
    # of a homogeneous solid ellipsoid.
    division = 1.0 / 5.0
    firstPart = division * mass
    I1 =  firstPart * (b**2 + c**2)
    I2 = firstPart * (a**2 + c**2)
    I3 = firstPart * (a**2 + b**2)

    # Return the inertia tensor in the body frame.
    return np.diag([I1, I2, I3])


def capsule_inertia(mass, r, l):
    # The capsule is aligned with the y-axis.
    # r is the radius and l is the length of the cylindrical section.
    # Assume a uniform mass density.

    # Compute the volumes of the cylinder and the hemispheres.
    V_cylinder = np.pi * r**2 * l
    V_hemisphere = 2.0 / 3.0 * np.pi * r**3
    V_total = V_cylinder + 2 * V_hemisphere
    # Compute the mass density of the capsule.
    density = mass / V_total
    # Compute the mass of each individual component.
    M_cylinder = density * V_cylinder
    M_hemisphere = density * V_hemisphere
    # Compute the longitudinal moment of inertia (y-axis).
    I2 = 

    # Compute the transverse moments of inertia (x and z axes).
    # Use the parallel-axis theorem when necessary.
    I1 = ...
    I3 = ...

    # Return the inertia tensor in the body frame.
    return np.diag([I1, I2, I3])