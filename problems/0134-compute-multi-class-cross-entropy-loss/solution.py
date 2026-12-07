import numpy as np

def compute_cross_entropy_loss(predicted_probs: np.ndarray, true_labels: np.ndarray, epsilon = 1e-15) -> float:
    x = [sum(np.array(x)*np.array(y)) for x,y in zip(predicted_probs,true_labels)]
    x = [np.log(i+epsilon) for i in x]
    return (sum(x)/len(x))*-1
