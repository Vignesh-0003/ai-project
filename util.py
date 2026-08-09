import math


def get_distance(points):
    """
    Calculate Euclidean distance between two points.
    points: [(x1, y1), (x2, y2)]
    """

    (x1, y1), (x2, y2) = points

    return math.hypot(x2 - x1, y2 - y1)


def get_angle(a, b, c):
    """
    Calculate angle between three points.
    a, b, c are (x, y) tuples.
    Angle is calculated at point b.
    """

    ax, ay = a
    bx, by = b
    cx, cy = c

    # Vectors
    ab = (ax - bx, ay - by)
    cb = (cx - bx, cy - by)

    # Dot product
    dot_product = ab[0] * cb[0] + ab[1] * cb[1]

    # Magnitudes
    magnitude_ab = math.hypot(ab[0], ab[1])
    magnitude_cb = math.hypot(cb[0], cb[1])

    # Prevent division by zero
    if magnitude_ab == 0 or magnitude_cb == 0:
        return 0

    # Compute cosine safely
    cos_angle = dot_product / (magnitude_ab * magnitude_cb)

    # Clamp value to prevent math domain error
    cos_angle = max(-1.0, min(1.0, cos_angle))

    # Angle in radians
    angle = math.acos(cos_angle)

    # Convert to degrees
    return math.degrees(angle)