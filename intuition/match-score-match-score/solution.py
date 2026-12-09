import numpy as np
def match(taste, movie):
    return sum(np.array(taste) * np.array(movie))
