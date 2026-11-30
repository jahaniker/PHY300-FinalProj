import numpy as np


def ellipsoid_inertia(mass, a, b, c):

    raise NotImplementedError("Complete the create_ellipsoid function.")

    # a, b and c are the semi-axes of the ellipsoid
    # along the x, y and z axes, respectively.

    # Compute the three principal moments of inertia
    # of a homogeneous solid ellipsoid.
    # I1 = ...
    # I2 = ...
    # I3 = ...

    # Return the inertia tensor in the body frame.
    # return np.diag([I1, I2, I3])


def capsule_inertia(mass, r, l):

    raise NotImplementedError("Complete the create_ellipsoid function.")

    # The capsule is aligned with the y-axis.
    # r is the radius and l is the length of the cylindrical section.
    # Assume a uniform mass density.

    # Compute the volumes of the cylinder and the hemispheres.

    # Compute the mass density of the capsule.

    # Compute the mass of each individual component.

    # Compute the longitudinal moment of inertia (y-axis).
    # I2 = ...

    # Compute the transverse moments of inertia (x and z axes).
    # Use the parallel-axis theorem when necessary.
    # I1 = ...
    # I3 = ...

    # Return the inertia tensor in the body frame.
    # return np.diag([I1, I2, I3])