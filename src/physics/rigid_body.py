import numpy as np


class RigidBody:

    '''
    A class is a blueprint for creating objects that share
    the same structure and functionality.

    We use a class to represent a rigid body because it allows us
    to group its physical properties and related operations
    into a single object.

    Each rigid body is an independent instance of this class,
    with its own mass, position, velocity, inertia tensor,
    angular velocity and orientation.

    A class typically contains:

    - Attributes: variables that store the properties of the object.
    - Methods: functions that define the behavior of the object.
    - The __init__ method: initializes the attributes when
      a new instance of the class is created.

    The parameter self refers to the current instance of the class
    and allows us to access its attributes and methods.
    '''

    def __init__(
        self,
        mass,
        position,
        velocity,
        inertia,
        angular_velocity,
        lambda_matrix,
        euler_angles
    ):

        self.mass = float(mass)

        # Translational state (inertial frame)
        self.position = np.array(position, dtype=float)
        self.velocity = np.array(velocity, dtype=float)

        # Rotational properties (body frame)
        self.inertia = np.array(inertia, dtype=float)
        self.angular_velocity = np.array(
            angular_velocity, dtype=float
        )

        # Euler angles
        self.euler_angles = np.array(euler_angles, dtype=float)

        # Rotation matrix: inertial frame to body frame
        self.lambda_matrix = np.array(
            lambda_matrix, dtype=float
        )

    def get_state(self):

        # Construct the complete state vector
        return np.concatenate((
            self.position,
            self.velocity,
            self.angular_velocity,
            self.euler_angles
        ))