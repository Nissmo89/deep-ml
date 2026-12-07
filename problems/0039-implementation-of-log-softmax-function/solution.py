import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
   m = max(scores)
   return [z-(m+np.log(sum(np.exp(scores-m)))) for z in scores]