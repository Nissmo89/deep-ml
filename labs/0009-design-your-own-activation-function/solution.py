# --- cell 1 ---
import numpy as np


def activation(x):
    """
    Modified E-Pi activation function.

    Args:
        x: NumPy array of any shape or a scalar.

    Returns:
        Activated values with the same shape as x.
    """

    x = np.asarray(x, dtype=np.float64)

    # Numerically stable equivalent of sqrt(x² + π)
    denominator = np.hypot(x, np.sqrt(np.pi))

    # Modified E-Pi activation
    output = x + 0.5 * (
        (x + np.e) / denominator
        - np.e / np.sqrt(np.pi)
    )

    return output