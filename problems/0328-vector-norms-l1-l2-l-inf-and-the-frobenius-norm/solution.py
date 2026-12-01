import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    match norm_type.lower():

        case 'frobenius':
            return np.linalg.norm(arr, ord='fro')

        case 'l1':
            return np.linalg.norm(arr.flatten(), ord=1)

        case 'l2':
            return np.linalg.norm(arr.flatten(), ord=2)

        case 'linf':
            return np.linalg.norm(arr.flatten(), ord=np.inf)

        case _:
            raise ValueError("Unsupported norm type")