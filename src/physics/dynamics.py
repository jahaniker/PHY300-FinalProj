import numpy as np


def euler_equations(angular_velocity, inertia, N):
    #Extract the principal moments of inertia
    I1, I2, I3 = np.diag(inertia)

    #Extract the angular velocity components in the body frame
    w1, w2, w3 = angular_velocity

    #Extract the external torque components in the body frame
    N1, N2, N3 = N

    #General Euler equations
    dw1 = (N1 + (I2 - I3) * w2 * w3) / I1
    dw2 = (N2 + (I3 - I1) * w3 * w1) / I2
    dw3 = (N3 + (I1 - I2) * w1 * w2) / I3

    #Return the time derivatives of the angular velocity
    return np.array([dw1, dw2, dw3])

def translational_equations(velocity, mass, F):
    # Time derivative of the center of mass position
    dposition = velocity

    # Time derivative of the center of mass velocity
    dvelocity = F / mass

    return dposition, dvelocity


