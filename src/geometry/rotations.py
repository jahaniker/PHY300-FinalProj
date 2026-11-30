import numpy as np


def lambda_1(angle):
    
    raise NotImplementedError("Complete the create_ellipsoid function.")
    # Coordinate transformation around axis 1

    # return ...

def lambda_3(angle):
    raise NotImplementedError("Complete the create_ellipsoid function.")
    # Coordinate transformation around axis 3


    # return 


def euler_rotation_matrix(phi, theta, psi):
    raise NotImplementedError("Complete the create_ellipsoid function.")
    # Euler rotation matrix following Marion's 3-1-3 convention
    # Transforms vectors from the inertial frame to the body frame

    # return 


def compute_rotation_matrices(angles):

    # Number of time samples
    n = len(angles)

    # Allocate memory for the rotation matrices
    lambda_matrices = np.zeros((n, 3, 3))

    # Compute the rotation matrix at each time sample
    for i in range(n):

        phi, theta, psi = angles[i]

        lambda_matrices[i] = euler_rotation_matrix(
            phi, theta, psi
        )

    return lambda_matrices