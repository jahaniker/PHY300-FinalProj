import numpy as np

from physics.dynamics import translational_equations, euler_equations
from physics.kinematics import euler_angle_rates
from physics.integrators import rk4_step
from physics.collision_response import collision_response

from geometry.rotations import euler_rotation_matrix
from geometry.collision_detection import (
    intersection_test,
    contact_geometry
)

def advance_rigid_body(state, mass, inertia, F, N, dt):

    # Define the system of differential equations
    def f(t, y):

        # Extract the state variables
        position = y[0:3]
        velocity = y[3:6]
        omega = y[6:9]
        angles = y[9:12]

        # Translational equations
        dposition, dvelocity = translational_equations(
            velocity, mass, F
        )

        # Euler's equations
        domega = euler_equations(omega, inertia, N)

        # Euler angle rates
        dangles = euler_angle_rates(angles, omega)

        # Combine all time derivatives
        return np.concatenate((
            dposition,
            dvelocity,
            domega,
            dangles
        ))

    # Advance the state using RK4
    new_state = rk4_step(f, 0.0, state, dt)

    return new_state

def collision_time(capsule1, capsule2,
                   state1, state2,
                   body1, body2,
                   F1, F2, N1, N2,
                   dt, tol=1e-8, maxiter=100):
    # Initialize the time interval
    t_low = 0.0
    t_high = dt

    # Bisection method
    for i in range(maxiter):

        # Compute the midpoint
        t_mid = 0.5 * (t_low + t_high)

        # Advance both bodies from their initial states
        newState1 = advance_rigid_body(state1, body1.mass, body1.inertia, F1, N1, t_mid)
        newState2 = advance_rigid_body(state2, body2.mass, body2.inertia, F2, N2, t_mid)

        # Extract the center of mass positions
        R1 =newState1[0:3]
        R2 =newState2[0:3]

        # Compute the rotation matrices
        lambda1 = euler_rotation_matrix(*newState1[9:12])
        lambda2 = euler_rotation_matrix(*newState2[9:12])

        # Check for intersection at the midpoint
        collision, d, P, Q = intersection_test(capsule1, capsule2, R1, R2, lambda1, lambda2)

        # Update the time interval
        if collision:
            t_high = t_mid 
        else:
            t_low = t_mid  

        # Check convergence
        if t_high - t_low < tol:
            break

    # Return the estimated collision time
    return t_high


def collision_step(capsule1, capsule2,
                   state1, state2,
                   body1, body2,
                   F1, F2, N1, N2,
                   dt, e):

    # ---------------------------------------
    # Predict the new states
    # ---------------------------------------

    new_state1 = advance_rigid_body(
        state1, body1.mass, body1.inertia,
        F1, N1, dt
    )

    new_state2 = advance_rigid_body(
        state2, body2.mass, body2.inertia,
        F2, N2, dt
    )

    # Extract the predicted positions
    R1_new = new_state1[0:3]
    R2_new = new_state2[0:3]

    # Compute the predicted rotation matrices
    lambda1_new = euler_rotation_matrix(*new_state1[9:12])
    lambda2_new = euler_rotation_matrix(*new_state2[9:12])

    # ---------------------------------------
    # Collision detection
    # ---------------------------------------

    collision, d, P, Q = intersection_test(
        capsule1, capsule2,
        R1_new, R2_new,
        lambda1_new, lambda2_new
    )

    # ---------------------------------------
    # Handle collision
    # ---------------------------------------

    if collision:

        # Determine the collision time
        t_collision = collision_time(
            capsule1, capsule2,
            state1, state2,
            body1, body2,
            F1, F2, N1, N2,
            dt
        )

        # Advance both bodies to the collision time
        state1_collision = advance_rigid_body(
            state1, body1.mass, body1.inertia,
            F1, N1, t_collision
        )

        state2_collision = advance_rigid_body(
            state2, body2.mass, body2.inertia,
            F2, N2, t_collision
        )

        # Extract the positions at the collision time
        R1_collision = state1_collision[0:3]
        R2_collision = state2_collision[0:3]

        # Compute the rotation matrices
        lambda1_collision = euler_rotation_matrix(
            *state1_collision[9:12]
        )

        lambda2_collision = euler_rotation_matrix(
            *state2_collision[9:12]
        )

        # Compute the closest points at the collision time
        collision, d, P, Q = intersection_test(
            capsule1, capsule2,
            R1_collision, R2_collision,
            lambda1_collision, lambda2_collision
        )

        # Compute the contact geometry
        r1, l1 = capsule1
        r2, l2 = capsule2

        C, n = contact_geometry(P, Q, r1, r2)

        # Apply the collision impulse
        state1_post, state2_post, j = collision_response(
            state1_collision,
            state2_collision,
            body1.mass,
            body2.mass,
            body1.inertia,
            body2.inertia,
            C, n, e
        )

        # Integrate the remaining time
        dt_remaining = dt - t_collision

        new_state1 = advance_rigid_body(
            state1_post,
            body1.mass, body1.inertia,
            F1, N1, dt_remaining
        )

        new_state2 = advance_rigid_body(
            state2_post,
            body2.mass, body2.inertia,
            F2, N2, dt_remaining
        )

    # Return the final states
    return new_state1, new_state2


def simulate_collisions(capsule1, capsule2,
                        body1, body2,
                        F1, F2, N1, N2,
                        dt, total_time, e):

    # Number of time steps
    nsteps = int(round(total_time/dt))

    # Create the time array
    time = np.arange(nsteps + 1)*dt

    # Allocate arrays to store the states
    states1 = np.zeros((nsteps + 1, 12))
    states2 = np.zeros((nsteps + 1, 12))

    # Store the initial states
    states1[0] = body1.get_state()
    states2[0] = body2.get_state()

    # Time integration loop
    for i in range(nsteps):

        states1[i+1], states2[i+1] = collision_step(
            capsule1, capsule2,
            states1[i], states2[i],
            body1, body2,
            F1, F2, N1, N2,
            dt, e
        )

    return time, states1, states2


def simulate_rigid_bodies(
    bodies, collision_geometries,
    forces, torques,
    dt, total_time,
    enable_collisions=False,
    e=1.0
):

    nbodies = len(bodies)

    # ---------------------------------------
    # Identify supported collision pairs
    # ---------------------------------------

    collision_pairs = []

    if enable_collisions:

        for j in range(nbodies):

            for k in range(j+1, nbodies):

                if (
                    collision_geometries[j] is None
                    or collision_geometries[k] is None
                ):

                    print(
                        f"WARNING: Collision detection and response "
                        f"between Body {j+1} and Body {k+1} "
                        f"are not implemented for ellipsoids."
                    )

                    continue

                collision_pairs.append((j, k))

    # ---------------------------------------
    # Simulation of two colliding capsules
    # ---------------------------------------

    if nbodies == 2 and collision_pairs == [(0, 1)]:

        time, states1, states2 = simulate_collisions(
            collision_geometries[0],
            collision_geometries[1],
            bodies[0],
            bodies[1],
            forces[0],
            forces[1],
            torques[0],
            torques[1],
            dt,
            total_time,
            e
        )

        return time, np.array([states1, states2])

    # ---------------------------------------
    # Allocate memory
    # ---------------------------------------

    nsteps = int(round(total_time/dt))

    time = np.arange(nsteps+1)*dt

    states = np.zeros(
        (nbodies, nsteps+1, 12)
    )

    # Store initial states
    for j in range(nbodies):

        states[j, 0] = bodies[j].get_state()

    # ---------------------------------------
    # Time integration
    # ---------------------------------------

    for i in range(nsteps):

        current_states = states[:, i].copy()

        predicted_states = np.zeros_like(
            current_states
        )

        # Advance all rigid bodies
        for j in range(nbodies):

            predicted_states[j] = advance_rigid_body(
                current_states[j],
                bodies[j].mass,
                bodies[j].inertia,
                forces[j],
                torques[j],
                dt
            )

        # ---------------------------------------
        # Detect collisions
        # ---------------------------------------

        first_collision = None
        first_collision_time = dt

        for j, k in collision_pairs:

            collision, d, P, Q = intersection_test(
                collision_geometries[j],
                collision_geometries[k],
                predicted_states[j, 0:3],
                predicted_states[k, 0:3],
                euler_rotation_matrix(
                    *predicted_states[j, 9:12]
                ),
                euler_rotation_matrix(
                    *predicted_states[k, 9:12]
                )
            )

            if collision:

                t_collision = collision_time(
                    collision_geometries[j],
                    collision_geometries[k],
                    current_states[j],
                    current_states[k],
                    bodies[j],
                    bodies[k],
                    forces[j],
                    forces[k],
                    torques[j],
                    torques[k],
                    dt
                )

                # Identify the earliest detected collision
                if (
                    first_collision is None
                    or t_collision < first_collision_time
                ):

                    first_collision = (j, k)
                    first_collision_time = t_collision

        # ---------------------------------------
        # No collision
        # ---------------------------------------

        if first_collision is None:

            states[:, i+1] = predicted_states

        # ---------------------------------------
        # Resolve the earliest collision
        # ---------------------------------------

        else:

            j, k = first_collision

            # Advance all bodies to the collision time
            collision_states = np.zeros_like(
                current_states
            )

            for n in range(nbodies):

                collision_states[n] = advance_rigid_body(
                    current_states[n],
                    bodies[n].mass,
                    bodies[n].inertia,
                    forces[n],
                    torques[n],
                    first_collision_time
                )

            # Compute contact geometry
            collision, d, P, Q = intersection_test(
                collision_geometries[j],
                collision_geometries[k],
                collision_states[j, 0:3],
                collision_states[k, 0:3],
                euler_rotation_matrix(
                    *collision_states[j, 9:12]
                ),
                euler_rotation_matrix(
                    *collision_states[k, 9:12]
                )
            )

            r1, l1 = collision_geometries[j]
            r2, l2 = collision_geometries[k]

            C, normal = contact_geometry(
                P, Q, r1, r2
            )

            # Apply the existing collision response
            state1_post, state2_post, impulse = (
                collision_response(
                    collision_states[j],
                    collision_states[k],
                    bodies[j].mass,
                    bodies[k].mass,
                    bodies[j].inertia,
                    bodies[k].inertia,
                    C,
                    normal,
                    e
                )
            )

            collision_states[j] = state1_post
            collision_states[k] = state2_post

            # Advance all bodies during the remaining time
            dt_remaining = dt - first_collision_time

            for n in range(nbodies):

                states[n, i+1] = advance_rigid_body(
                    collision_states[n],
                    bodies[n].mass,
                    bodies[n].inertia,
                    forces[n],
                    torques[n],
                    dt_remaining
                )

    return time, states