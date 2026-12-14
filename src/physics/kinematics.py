import numpy as np


def euler_angle_rates(euler_angles, angular_velocity):
    # Extract the Euler angles
    phi, theta, psi = euler_angles

    # Extract the angular velocity components in the body frame
    w1, w2, w3 = angular_velocity

    # Compute the denominator
    sin_theta = np.sin(theta)

    # Regularization parameter
    epsilon = 1e-4

    # Regularize the denominator near Euler angle singularities
    if abs(sin_theta) < epsilon:

        print("Warning: Euler angle singularity regularized.")
        print("Theta (rad):", theta)

        sin_theta = np.copysign(epsilon, sin_theta)

    # Compute the time derivatives of the Euler angles
    cos_psi = np.cos(psi)
    sin_psi = np.sin(psi)

    dphi = (w2 * cos_psi + w1 * sin_psi) / sin_theta

    dtheta =  w1 * cos_psi - w2 * sin_psi

    dpsi = w3 - dphi * np.cos(theta)

    return np.array([dphi, dtheta, dpsi])