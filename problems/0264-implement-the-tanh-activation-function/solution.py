import math

def tanh(x: float) -> float:
    e = 2.7183
    return ((e**x)-e**(x*-1))/((e**x)+e**(x*-1))