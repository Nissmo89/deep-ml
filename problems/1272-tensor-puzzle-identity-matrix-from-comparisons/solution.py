import numpy as np

def eye(n: int) -> np.ndarray:
    array = np.zeros((n,n))
    for i in range(len(array)):
        for j in range(len(array[i])):
            if i == j:
                array[i][j] = 1
    return array


