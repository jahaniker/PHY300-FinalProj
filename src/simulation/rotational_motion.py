import numpy as np

from physics.dynamics import euler_equations
from physics.kinematics import euler_angle_rates
from physics.integrators import rk4_step


def simulate_rotational_motion(body, N, dt, total_time):

    # Define the system of differential equations
    def f(t, y):

        # Extract the angular velocity and Euler angles
        omega = y[:3]
        angles = y[3:]

        # Dynamical equations
        domega = euler_equations(omega, body.inertia, N)

        # Kinematic equations
        dangles = euler_angle_rates(angles, omega)

        # Combine all time derivatives
        return np.concatenate((domega, dangles))

    # Compute the number of integration steps
    nsteps = int(round(total_time / dt))

    # Create the time array
    time = np.arange(nsteps + 1) * dt

   # Allocate memory for the six state variables (w1,w2,w3,phi,theta,psi)<-- state's columns 
    state = np.zeros((nsteps + 1, 6))

    # Set the initial conditions
    state[0] = np.concatenate((
        body.angular_velocity,
        body.euler_angles
    ))

    # Time integration
    for i in range(nsteps):

        state[i + 1] = rk4_step(
            f, time[i], state[i], dt
        )

    # Extract the angular velocity and Euler angles
    omega = state[:, :3]
    angles = state[:, 3:]

    return time, omega, angles