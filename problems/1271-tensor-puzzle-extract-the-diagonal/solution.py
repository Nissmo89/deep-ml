import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    """Return the main diagonal of square matrix A."""
    ix = []
    for i in range(len(A)):
        for j in range(len(A[i])):
            if i == j:
                ix.append(A[i][j])
    return np.array(ix)

