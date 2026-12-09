
import numpy as np

def shadow(arrow, direction):
    arrow = np.asarray(arrow, dtype=float)
    direction = np.asarray(direction, dtype=float)

    direction_length = np.linalg.norm(direction)

    if direction_length == 0:
        raise ValueError("Direction cannot be a zero vector")

    dot_product = np.dot(arrow, direction)

    return (dot_product) / direction_length


