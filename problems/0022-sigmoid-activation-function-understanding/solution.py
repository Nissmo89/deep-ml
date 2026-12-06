import math

def sigmoid(z: float) -> float:
    result = 1 / (1+math.exp(z*-1))
    return round(result,4)