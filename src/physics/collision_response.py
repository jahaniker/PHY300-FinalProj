import numpy as np

from geometry.rotations import euler_rotation_matrix


def collision_response(state1, state2,
                       m1, m2, I1, I2,
                       C, n, e):
    # ---------------------------------------
    # Extract the state variables
    # ---------------------------------------

    R1 = state1[0:3]
    R2 = state2[0:3]

    v1 = state1[3:6]
    v2 = state2[3:6]

    omega1 = state1[6:9]
    omega2 = state2[6:9]

    angles1 = state1[9:12]
    angles2 = state2[9:12]

    # normalized normal
    normal = n / np.linalg.norm(n)

    # Rotation matrices
    lambda1 = euler_rotation_matrix(*angles1) # The * operator unpacks the array angles1 and passes its elements
    lambda2 = euler_rotation_matrix(*angles2)

    # ---------------------------------------
    # Contact geometry
    # ---------------------------------------

    # Lever arms in the inertial frame
    s1 = C - R1
    s2 = C - R2

    # ---------------------------------------
    # Relative velocity at the contact point
    # ---------------------------------------

    # Angular velocities in the inertial frame
    omega1_inertial = np.transpose(lambda1) @ omega1
    omega2_inertial = np.transpose(lambda2) @ omega2

    # Contact point velocities
    vC1 = v1 + np.cross(omega1_inertial, s1) 
    vC2 = v2 + np.cross(omega2_inertial, s2)

    # Relative velocity
    v_rel = vC2 - vC1

    # Normal component of the relative velocity
    vn = np.dot(v_rel,  normal)

    # Do not apply an impulse if the bodies are separating
    if vn >= 0:
        return state1.copy(), state2.copy(), 0.0

    # ---------------------------------------
    # Compute the collision impulse
    # ---------------------------------------

    # Inverse inertia tensors in the body frame
    I1_inv = np.transpose(lambda1) @ np.linalg.inv(I1) @ lambda1
    I2_inv = np.transpose(lambda2) @ np.linalg.inv(I2) @ lambda2


    # Impulse magnitude
    top = -(1.0 + e) * vn
    cross1 = np.linalg.cross(I1_inv @ np.linalg.cross(s1, normal), s1)
    cross2 = np.linalg.cross(I2_inv @ np.linalg.cross(s2, normal), s2)
    bottom = (1.0 / m1) + (1.0 / m2) + np.dot(cross1 + cross2, normal)
    j = top / bottom
    J = j * normal
    # ---------------------------------------
    # Update translational velocities
    # ---------------------------------------

    v1_new = v1 - J / m1
    v2_new = v2 + J / m2

    # ---------------------------------------
    # Update angular velocities in the body frame
    # ---------------------------------------

    omega1_new = omega1 - j * (np.linalg.inv(I1) @ (lambda1 @ np.linalg.cross(s1, normal)))
    omega2_new = omega2 + j * (np.linalg.inv(I2) @ (lambda2 @ np.linalg.cross(s2, normal)))

    # ---------------------------------------
    # Construct the post-collision states
    # ---------------------------------------

    new_state1 = state1.copy()
    new_state2 = state2.copy()

    new_state1[3:6] = v1_new
    new_state2[3:6] = v2_new

    new_state1[6:9] = omega1_new
    new_state2[6:9] = omega2_new

    return new_state1, new_state2, j