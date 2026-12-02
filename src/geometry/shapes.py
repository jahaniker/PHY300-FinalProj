import numpy as np


def create_ellipsoid(a, b, c, resolution=40):
    # Create equally spaced values for the azimuthal and polar angles
    # in spherical coordinates using the given mesh resolution.
    u = np.linspace(0.0, 2 * np.pi, resolution)
    v = np.linspace(0.0, np.pi, resolution)

    # Create the meshgrid using u and v.
    U, V = np.meshgrid(u,v)

    # Compute the Cartesian coordinates of the ellipsoid
    # using the spherical parametrization and the meshgrids U and V.
    X = a * np.cos(U) * np.sin(V)
    Y = b * np.sin(U) * np.sin(V)
    Z = c * np.cos(V)

    return X, Y, Z


def create_capsule(r, l, resolution=30):

    # The capsule is aligned with the y-axis.
    # r is the radius and l is the length of the cylindrical section.

    # Azimuthal angle
    # Create equally spaced values for the azimuthal angle,
    # measured from the positive x-axis in the xz-plane.
    u = np.linspace(0.0, 2 * np.pi, resolution)

    # --------------------------------------------------
    # Top hemisphere
    # --------------------------------------------------

    # Create equally spaced values for the polar angle,
    # measured from the positive y-axis, covering the top hemisphere.
    v = np.linspace(0.0, np.pi / 2.0, resolution)

    # Create the meshgrid using u and v.
    U, V = np.meshgrid(u,v)

    # Compute the Cartesian coordinates of the top hemisphere
    # using spherical coordinates and the meshgrids U and V.
    # Take into account the position of the hemisphere's center.
    X_top = r * np.cos(U) * np.sin(V)
    Y_top = l/2.0 + r * np.cos(V)
    Z_top = r * np.sin(U) * np.sin(V)

    # --------------------------------------------------
    # Cylinder
    # --------------------------------------------------

    # Create equally spaced y-coordinates along the cylinder's
    # longitudinal axis, from l/2 to -l/2.
    y = np.linspace(l/2.0, -l/2.0, resolution)

    # Create the meshgrid using u and y.
    U, Y_cylinder = np.meshgrid(u, y)

    # Compute the remaining Cartesian coordinates using cylindrical
    # coordinates, consistently with the previous parametrization.
    X_cylinder = r * np.cos(U)
    Z_cylinder = r * np.sin(U)

    # --------------------------------------------------
    # Bottom hemisphere
    # --------------------------------------------------

    # Create equally spaced values for the polar angle,
    # measured from the positive y-axis, covering the bottom hemisphere.
    v = np.linspace(np.pi / 2.0, np.pi, resolution)

    # Create the meshgrid using u and v.
    U, V = np.meshgrid(u,v)

    # Compute the Cartesian coordinates of the bottom hemisphere
    # using spherical coordinates and the meshgrids U and V.
    # Take into account the position of the hemisphere's center.
    X_bottom = r * np.cos(U) * np.sin(V)
    Y_bottom = -l/2.0 + r * np.cos(V)
    Z_bottom = r * np.sin(U) * np.sin(V)

    # --------------------------------------------------
    # Combine the three surfaces
    # --------------------------------------------------

    # Stack the coordinate matrices vertically to create
    # a single mesh representing the entire capsule.
    X = np.vstack((X_top, X_cylinder, X_bottom))
    Y = np.vstack((Y_top, Y_cylinder, Y_bottom))
    Z = np.vstack((Z_top, Z_cylinder, Z_bottom))

    return X, Y, Z