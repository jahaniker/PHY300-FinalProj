import numpy as np


def capsule_segment(position, lambda_matrix, l):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # Segment endpoints in the body frame


    # Transform endpoints to the inertial frame


    # return A, B

# Closest point on a segment to a given point
def closest_point_segment(P, A, B):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # ...

    # return A + t*AB

def closest_segments(A, B, C, D):

   '''
    Compute the minimum distance between two line segments AB and CD
    in three-dimensional space, and find the corresponding closest
    points P and Q.

    Unlike in 2D, two non-parallel lines in 3D do not necessarily
    intersect. Therefore, finding the intersection point is not enough.

    Consider the following three cases:

    Case 1: Interior solution
    -------------------------
    Parametrize the two segments as:

        P = A + t * AB
        Q = C + u * CD

    where t and u belong to the interval [0, 1].

    Find the values of t and u that minimize the squared distance
    between P and Q.

    To do so, compute the partial derivatives of the squared distance
    with respect to t and u, set them equal to zero, and solve the
    resulting system of two linear equations.

    If both parameters belong to the interval [0, 1], return the
    minimum distance and the corresponding points P and Q.

    Case 2: Endpoint-to-segment solution
    ------------------------------------
    If the interior solution is not valid, compute the distance
    from each endpoint to the opposite segment.

    Consider the following four candidates:

        - Point A and its closest point on segment CD.
        - Point B and its closest point on segment CD.
        - Point C and its closest point on segment AB.
        - Point D and its closest point on segment AB.

    Use the closest_point_segment() function to obtain these points.

    Select the candidate with the minimum distance, following
    the same approach as in the 2D collision detection lab.

    Case 3: Parallel segments
    -------------------------
    When the segments are parallel, there may be multiple pairs
    of points with the same minimum distance.

    Identify all candidates that have the same minimum distance
    within a numerical tolerance.

    Average their corresponding points P and Q to obtain a
    representative pair of closest points. This avoids arbitrarily
    selecting an endpoint when multiple solutions exist.

    Return:
        distance: Minimum distance between the two segments.
        P: Closest point on segment AB.
        Q: Closest point on segment CD.
    '''



    # return np.linalg.norm(P - Q), P, Q


# Capsule-capsule intersection test
def intersection_test(capsule1, capsule2,
                      R1, R2, lambda1, lambda2):
    raise NotImplementedError("Complete the create_ellipsoid function.")

    # r1, l1 = capsule1
    # r2, l2 = capsule2

    # # Central segments
    A, B = capsule_segment(R1, lambda1, l1)
    # C, D = capsule_segment(R2, lambda2, l2)

    # # Minimum distance between segments
    # d, P, Q = closest_segments(A, B, C, D)

    # # Collision condition
    # ...

    # return collision, d, P, Q

def contact_geometry(P, Q, r1, r2):
    raise NotImplementedError("Complete the create_ellipsoid function.")
    # # Compute the Euclidean distance between the closest points P and Q.
    # distance = ...

    # if distance < 1e-12:
    #     raise ValueError("Contact normal is undefined.")
    
    # # Normalize the vector Q - P to obtain the unit contact normal
    # # pointing from body 1 to body 2.

    # n = ...

    # # Contact points on the capsule surfaces
    # C1 = ...
    # C2 = ...

    # # Ideally, C1 and C2 coincide at the exact collision time.
    # # However, small numerical errors in the collision time
    # # estimation may result in a slight overlap between the bodies.
    # # Average both points to obtain a common contact point.
    # C = ...

    # return C, n