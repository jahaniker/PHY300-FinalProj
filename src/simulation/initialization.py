import numpy as np

from geometry.shapes import (
    create_ellipsoid,
    create_capsule
)

from geometry.rotations import euler_rotation_matrix

from physics.inertia import (
    ellipsoid_inertia,
    capsule_inertia
)

from physics.rigid_body import RigidBody


# ---------------------------------------
# Initialize a general rigid body
# ---------------------------------------

def initialize_body(config, section):

    # ---------------------------------------
    # Common rigid body parameters
    # ---------------------------------------

    geometry = config.get(
        section, "geometry"
    ).strip().lower()

    mass = config.getfloat(section, "mass")

    resolution = config.getint(
        "Visualization", "mesh_resolution"
    )

    # ---------------------------------------
    # Geometry and inertia tensor
    # ---------------------------------------

    if geometry == "ellipsoid":

        a = config.getfloat(section, "a")
        b = config.getfloat(section, "b")
        c = config.getfloat(section, "c")

        inertia = ellipsoid_inertia(
            mass, a, b, c
        )

        mesh = create_ellipsoid(
            a, b, c, resolution
        )

        dimensions = (a, b, c)

        # Ellipsoid collisions are not implemented
        collision_geometry = None

    elif geometry == "capsule":

        r = config.getfloat(section, "r")
        l = config.getfloat(section, "l")

        inertia = capsule_inertia(
            mass, r, l
        )

        mesh = create_capsule(
            r, l, resolution
        )

        dimensions = (r, l/2 + r, r)

        # Capsule collision parameters
        collision_geometry = (r, l)

    else:

        raise ValueError(
            f"Unknown geometry: {geometry}"
        )

    # ---------------------------------------
    # Initial orientation
    # ---------------------------------------

    euler_angles = np.deg2rad([
        config.getfloat(section, "phi"),
        config.getfloat(section, "theta"),
        config.getfloat(section, "psi")
    ])

    lambda_matrix = euler_rotation_matrix(
        *euler_angles
    )

    # Check rotation matrix orthogonality
    assert np.allclose(
        lambda_matrix @ lambda_matrix.T,
        np.eye(3)
    )

    # Verify that the determinant is approximately +1,
    # ensuring that the orthogonal matrix represents a proper
    # rotation rather than a reflection.
    assert np.isclose(
        np.linalg.det(lambda_matrix), 1.0
    )

    # ---------------------------------------
    # Initial position and velocities
    # ---------------------------------------

    # Center of mass position in the inertial frame
    position = np.array([
        float(value) for value in
        config.get(
            section, "initial_position_CM"
        ).split(",")
    ])

    # Center of mass velocity in the inertial frame
    velocity = np.array([
        float(value) for value in
        config.get(
            section, "initial_velocity_CM"
        ).split(",")
    ])

    # Angular velocity in the body frame
    angular_velocity = np.array([
        float(value) for value in
        config.get(
            section,
            "initial_angular_velocities_body_system"
        ).split(",")
    ])

    # ---------------------------------------
    # Create rigid body
    # ---------------------------------------

    body = RigidBody(
        mass,
        position,
        velocity,
        inertia,
        angular_velocity,
        lambda_matrix,
        euler_angles
    )

    return body, mesh, dimensions, collision_geometry


# ---------------------------------------
# Capsule initialization
# Backward compatibility
# ---------------------------------------

def initialize_capsule(config, section):

    # Support previous configuration files
    if not config.has_option(section, "geometry"):

        config.set(section, "geometry", "capsule")

    if config.get(section, "geometry").strip().lower() != "capsule":

        raise ValueError(
            "The selected body is not a capsule."
        )

    body, mesh, dimensions, collision_geometry = (
        initialize_body(config, section)
    )

    r, l = collision_geometry

    return body, mesh, r, l