import numpy as np

from geometry.rotations import euler_rotation_matrix


def collision_response(state1, state2,
                       m1, m2, I1, I2,
                       C, n, e):
raise NotImplementedError("Complete the create_ellipsoid function.")
#     # ---------------------------------------
#     # Extract the state variables
#     # ---------------------------------------

#     R1 = state1[0:3]
#     R2 = state2[0:3]

#     v1 = state1[3:6]
#     v2 = state2[3:6]

#     omega1 = state1[6:9]
#     omega2 = state2[6:9]

#     angles1 = state1[9:12]
#     angles2 = state2[9:12]

#     # Rotation matrices
#     lambda1 = euler_rotation_matrix(*angles1) # The * operator unpacks the array angles1 and passes its elements
#     lambda2 = euler_rotation_matrix(*angles2)

#     # ---------------------------------------
#     # Contact geometry
#     # ---------------------------------------

#     # Lever arms in the inertial frame
#     s1 = ...
#     s2 = ...

#     # ---------------------------------------
#     # Relative velocity at the contact point
#     # ---------------------------------------

#     # Angular velocities in the inertial frame
#     omega1_inertial = ...
#     omega2_inertial = ...

#     # Contact point velocities
#     vC1 = ...
#     vC2 = ...

#     # Relative velocity
#     v_rel = ...

#     # Normal component of the relative velocity
#     vn = ...

#     # Do not apply an impulse if the bodies are separating
#     if vn >= 0:
#         return state1.copy(), state2.copy(), 0.0

#     # ---------------------------------------
#     # Compute the collision impulse
#     # ---------------------------------------

#     # Inverse inertia tensors in the body frame
#     I1_inv = ...
#     I2_inv = ...

# .

#     # Impulse magnitude
#     j = ...

#     # ---------------------------------------
#     # Update translational velocities
#     # ---------------------------------------

#     v1_new = ...
#     v2_new = ...

#     # ---------------------------------------
#     # Update angular velocities in the body frame
#     # ---------------------------------------

#     omega1_new = ...
#     omega2_new = ...

#     # ---------------------------------------
#     # Construct the post-collision states
#     # ---------------------------------------

#     new_state1 = ...
#     new_state2 = ...

#     new_state1[3:6] = ...
#     new_state2[3:6] = ...

#     new_state1[6:9] = ...
#     new_state2[6:9] = ...

#     return new_state1, new_state2, j