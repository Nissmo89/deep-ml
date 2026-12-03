import numpy as np

# def l2_normalize(x: np.ndarray, axis: int = -1, eps: float = 1e-12) -> list:
#     try:
#        return x/np.linalg.norm(x,ord=2,axis=axis)
#     except ValueError:
#         return x/np.linalg.norm(x,ord=2,axis=axis)[0]


def l2_normalize(arr: np.ndarray, axis: int, eps: float = 1e-12) -> np.ndarray:

    norms = np.linalg.norm(arr, axis=axis, keepdims=True)

    # Avoid division by zero
    norms = np.where(norms == 0, 1, norms)

    return arr / norms