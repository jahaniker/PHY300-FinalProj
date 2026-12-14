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
    # Get first the inertial moments of an ellipsoid
    IE1, IE2, IE3 = np.diag(ellipsoid_inertia(2.0 * M_hemisphere, r, r, r))
    #Now get the Distances for the CM of hemisphere to calculate Steiner later
    D_Hemisphere = 3.0 * r / 8.0 # sphere CM to hemisphere CM
    D_Capsule = l / 2.0 + 3.0 * r / 8.0 # hemisphere CM to Capsule CM
    I1_hemispheres = IE1 - M_hemisphere * 2.0 * D_Hemisphere**2 +  M_hemisphere * 2.0 * D_Capsule**2 #2 half hemisphere I = Hemisphere I
    I2_hemispheres = IE2
    I3_hemispheres = IE3 - M_hemisphere * 2.0 * D_Hemisphere**2 +  M_hemisphere * 2.0 * D_Capsule**2 #2 half hemisphere I = Hemisphere I

    # CYLINDER MOMENTS OF INERTIA (I1 == I3)
    I1_cylinder = M_cylinder / 2.0 * (r**2 / 2.0 + l**2 / 6.0)
    I2_cylinder = M_cylinder * r**2 /2.0 # longitudinal axis

    I2 = I2_cylinder + I2_hemispheres

    # Compute the transverse moments of inertia (x and z axes).
    # Use the parallel-axis theorem when necessary.
    I1 = I1_cylinder + I1_hemispheres
    I3 = I1_cylinder + I3_hemispheres

    # Return the inertia tensor in the body frame.
    return np.diag([I1, I2, I3])