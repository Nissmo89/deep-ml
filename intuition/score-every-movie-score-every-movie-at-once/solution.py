import numpy as np
def scores(movies, taste):
    return [sum(np.array(x)*np.array(taste)) for x in movies]
