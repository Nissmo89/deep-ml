import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Outer product of 1-D arrays a and b via broadcasting."""
    # Your code here
    new_nd_Array = []
    for i in a:
      new_nd_Array.append(b*i)
    return np.array(new_nd_Array)
    

    
