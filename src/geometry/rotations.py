import numpy as np

#Rotation around Axis-1
def lambda_1(angle):
    # Coordinate transformation around axis 1
    return np.array([
        [1.0 ,0.0 , 0.0],
        [0.0, np.cos(angle), np.sin(angle)],
        [0.0, -np.sin(angle), np.cos(angle)]])

def lambda_2(angle):
    # Coordinate transformation around axis 2
    return np.array([
        [np.cos(angle), 0.0, -np.sin(angle)],
        [0.0, 1.0, 0.0],
        [np.sin(angle), 0.0, np.cos(angle)]])

#Rotation around Axis-3
def lambda_3(angle):
    # Coordinate transformation around axis 3
    return np.array([
        [np.cos(angle), np.sin(angle), 0.0],
        [-np.sin(angle), np.cos(angle), 0.0],
        [0.0 ,0.0 , 1.0]])


def euler_rotation_matrix(phi, theta, psi):
    # Euler rotation matrix following Marion's 3-1-3 convention
    # Transforms vectors from the inertial frame to the body frame

    return lambda_3(psi) @ lambda_1(theta) @ lambda_3(phi)


def compute_rotation_matrices(angles):

    # Number of time samples
    n = len(angles)

    # Allocate memory for the rotation matrices
    lambda_matrices = np.zeros((n, 3, 3))

    # Compute the rotation matrix at each time sample
    for i in range(n):

        phi, theta, psi = angles[i]

        lambda_matrices[i] = euler_rotation_matrix( phi, theta, psi )

    return lambda_matrices