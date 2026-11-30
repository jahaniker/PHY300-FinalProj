import numpy as np
from geometry.rotations import euler_rotation_matrix

def translational_kinetic_energy(mass, velocity):

    # return ...


def rotational_kinetic_energy(inertia, angular_velocity):
    raise NotImplementedError("Complete the create_ellipsoid function.")
    # return ...


def total_kinetic_energy(mass, velocity, inertia, angular_velocity):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # ...

    # return T_trans + T_rot

def mechanical_energy(kinetic_energy, potential_energy):
    raise NotImplementedError("Complete the create_ellipsoid function.")
    # return ...

def linear_momentum(mass, velocity):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # return ...

def angular_momentum(inertia, angular_velocity):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # return ...


def absolute_error(values, reference):

    return np.abs(values - reference)


def relative_error(values, reference):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # if reference == 0:
    #     raise ValueError("Reference value cannot be zero.")

    # return absolute_error(values, reference) / np.abs(reference)

def angular_momentum_inertial(inertia, angular_velocity, lambda_matrix):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # # Compute angular momentum in the body frame
    # L_body = ...

    # # Transform angular momentum to the inertial frame
    # L_inertial = ...

    # return L_inertial

def vector_relative_error(values, reference):

    # Compute the magnitude of the reference vector
    reference_norm = np.linalg.norm(reference)

    if reference_norm == 0:
        raise ValueError("Reference vector cannot be zero.")

    # Compute the relative error for each vector
    return np.linalg.norm(
        values - reference, axis=-1
    ) / reference_norm

def compute_system_conserved_quantities(bodies, states_list):

    # Number of stored states
    n = len(states_list[0])

    # Allocate arrays
    T_trans = np.zeros(n)
    T_rot = np.zeros(n)
    T_total = np.zeros(n)

    P_total = np.zeros((n, 3))
    L_total = np.zeros((n, 3))

    # Loop over all rigid bodies
    for body, states in zip(bodies, states_list):

        # Loop over all stored states
        for i in range(n):

            # Extract the state variables
            position = states[i, 0:3]
            velocity = states[i, 3:6]
            omega = states[i, 6:9]
            angles = states[i, 9:12]

            # Compute the rotation matrix
            lambda_matrix = euler_rotation_matrix(*angles)

            # Translational kinetic energy
            T_trans[i] += translational_kinetic_energy(
                body.mass, velocity
            )

            # Rotational kinetic energy
            T_rot[i] += rotational_kinetic_energy(
                body.inertia, omega
            )

            # Total kinetic energy
            T_total[i] += total_kinetic_energy(
                body.mass, velocity,
                body.inertia, omega
            )

            # Linear momentum
            P = linear_momentum(body.mass, velocity)

            P_total[i] += P

            # Orbital angular momentum
            L_orbital = np.cross(position, P)

            # Spin angular momentum in the inertial frame
            L_spin = angular_momentum_inertial(
                body.inertia, omega, lambda_matrix
            )

            # Total angular momentum
            L_total[i] += L_orbital + L_spin

    return T_trans, T_rot, T_total, P_total, L_total
