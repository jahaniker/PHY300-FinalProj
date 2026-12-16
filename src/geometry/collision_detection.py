import numpy as np


def capsule_segment(position, lambda_matrix, l):
    # Segment endpoints in the body frame
    A_body = np.array([0.0, -l / 2.0, 0.0])
    B_body = np.array([0.0,  l / 2.0, 0.0])

    # Transform endpoints to the inertial frame
    A = position + np.transpose(lambda_matrix) @ A_body
    B = position + np.transpose(lambda_matrix) @ B_body

    return A, B

# Closest point on a segment to a given point
def closest_point_segment(P, A, B):
    AB = B - A
    AP = P - A

    denominator = np.dot(AB, AB)
    if denominator < 1e-12:
        return A.copy()

    t = np.dot(AP, AB) / denominator
    t = np.clip(t, 0.0, 1.0)

    return A + t*AB

def closest_segments(A, B, C, D):

#    '''
#     Compute the minimum distance between two line segments AB and CD
#     in three-dimensional space, and find the corresponding closest
#     points P and Q.

#     Unlike in 2D, two non-parallel lines in 3D do not necessarily
#     intersect. Therefore, finding the intersection point is not enough.

#     Consider the following three cases:

#     Case 1: Interior solution
#     -------------------------
#     Parametrize the two segments as:

#         P = A + t * AB
#         Q = C + u * CD

#     where t and u belong to the interval [0, 1].

#     Find the values of t and u that minimize the squared distance
#     between P and Q.

#     To do so, compute the partial derivatives of the squared distance
#     with respect to t and u, set them equal to zero, and solve the
#     resulting system of two linear equations.

#     If both parameters belong to the interval [0, 1], return the
#     minimum distance and the corresponding points P and Q.

#     Case 2: Endpoint-to-segment solution
#     ------------------------------------
#     If the interior solution is not valid, compute the distance
#     from each endpoint to the opposite segment.

#     Consider the following four candidates:

#         - Point A and its closest point on segment CD.
#         - Point B and its closest point on segment CD.
#         - Point C and its closest point on segment AB.
#         - Point D and its closest point on segment AB.

#     Use the closest_point_segment() function to obtain these points.

#     Select the candidate with the minimum distance, following
#     the same approach as in the 2D collision detection lab.

#     Case 3: Parallel segments
#     -------------------------
#     When the segments are parallel, there may be multiple pairs
#     of points with the same minimum distance.

#     Identify all candidates that have the same minimum distance
#     within a numerical tolerance.

#     Average their corresponding points P and Q to obtain a
#     representative pair of closest points. This avoids arbitrarily
#     selecting an endpoint when multiple solutions exist.

#     Return:
#         distance: Minimum distance between the two segments.
#         P: Closest point on segment AB.
#         Q: Closest point on segment CD.
#     '''

    # CASE 1: Interior solution
    AB = B- A
    CD = D - C
    CA = A - C
    a = np.dot(AB, AB)
    b = np.dot(AB, CD)
    c = np.dot(CD, CD)
    d = np.dot(AB, CA)
    es =np.dot(CD, CA)
    # solve linear system for t and u
    denom = c*a - b**2
    parallel = denom <= 1e-12 * a * c 
    if denom > 1e-12: # valid solution for u
        u = (es * a - d * b) / denom
        if a > 1e-12: #valid solution for t
            t = (b * u - d) / a
            # check if valid t and u 
            if (0.0 <= t <= 1.0) and (0.0 <= u <= 1.0):
                # get values for P and Q
                P = A + t * AB
                Q = C + u * CD
                return np.linalg.norm(P - Q), P, Q

    # get minimum distances between segment pairs
    # similar to 2D version from homework3
    pairs = [
        (A, closest_point_segment(A, C, D)),   # t = 0
        (B, closest_point_segment(B, C, D)),   # t = 1
        (closest_point_segment(C, A, B), C),   # u = 0
        (closest_point_segment(D, A, B), D),   # u = 1 
        ]
    
    distances = np.array([np.linalg.norm(P - Q) for P, Q in pairs])

    # check if they are not parallel segments
    if not parallel:
        # CASE 2: Endpoint-to-segment solution
        k = np.argmin(distances) # get minimum candidates
        P, Q = pairs[k]
    else:
        # CASE 3: Parallel segments
        ties = np.flatnonzero( np.isclose(distances, distances.min(), rtol=0.0, atol=1e-10))
        
        P = np.mean([pairs[k][0] for k in ties], axis=0)
        Q = np.mean([pairs[k][1] for k in ties], axis=0)

    return np.linalg.norm(P - Q), P, Q


# Capsule-capsule intersection test
def intersection_test(capsule1, capsule2,
                      R1, R2, lambda1, lambda2):

    r1, l1 = capsule1
    r2, l2 = capsule2

    # Central segments
    A, B = capsule_segment(R1, lambda1, l1)
    C, D = capsule_segment(R2, lambda2, l2)

    # Minimum distance between segments
    d, P, Q = closest_segments(A, B, C, D)

    # Collision condition
    collision = d <= r1 + r2

    return collision, d, P, Q

def contact_geometry(P, Q, r1, r2):
    # Compute the Euclidean distance between the closest points P and Q.
    PQ = Q - P
    distance = np.sqrt(PQ[0]**2 + PQ[1]**2 + PQ[2]**2)

    if distance < 1e-12:
        raise ValueError("Contact normal is undefined.")
    
    # Normalize the vector Q - P to obtain the unit contact normal
    # pointing from body 1 to body 2.

    n = PQ / distance

    # Contact points on the capsule surfaces
    C1 = P + n * r1
    C2 = Q - n * r2

    # Ideally, C1 and C2 coincide at the exact collision time.
    # However, small numerical errors in the collision time
    # estimation may result in a slight overlap between the bodies.
    # Average both points to obtain a common contact point.
    C = (C1 + C2) / 2.0

    return C, n