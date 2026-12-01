import numpy as np

def triu_ones(n: int) -> np.ndarray:
    """n x n upper-triangular matrix of ones (including diagonal)."""
    # Your code here
    return np.array([
        [1 if i <= j else 0 for j in range(n)]
        for i in range(n)
    ])
