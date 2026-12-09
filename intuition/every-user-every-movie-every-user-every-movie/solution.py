import numpy as np
def all_scores(movies, tastes):
    n = len(movies)
    m = len(tastes.T)
    zeros_mat = np.zeros((n, m))
    for i in range(n):
        for j in range(m):
            zeros_mat[i][j] = sum(np.array(movies[i])*np.array(tastes.T[j]))
    return zeros_mat
