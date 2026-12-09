import numpy as np

def similarity(search, doc):
    return np.dot(search,doc) / (np.linalg.norm(search,ord=2)*np.linalg.norm(doc,ord=2))

