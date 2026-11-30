import numpy as np


def transform_mesh(mesh, lambda_matrix, position):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # X, Y, Z = mesh

    # # Store the original grid shape
    # shape = X.shape #(u size ,v size)

    # # Convert the coordinate grids into a matrix of points. Shape: (3, 1600).
    # points = np.vstack([
    #     X.ravel(), # ravel() flattens a multidimensional array into a one-dimensional array, row by row.
    #     Y.ravel(),
    #     Z.ravel()
    # ])

    # # Transform points from the body frame to the inertial frame
    # rotated_points = ...

    # # Add the center of mass position to obtain the coordinates
    # # of each point relative to the origin of the inertial frame.
    # transformed_points = ...

    # # Restore the original grid structure
    # X_new = transformed_points[0].reshape(shape) #select the xs (row 0)
    # Y_new = transformed_points[1].reshape(shape) #select the ys (row 1)
    # Z_new = transformed_points[2].reshape(shape) #select the zs (row 2)

    # return X_new, Y_new, Z_new