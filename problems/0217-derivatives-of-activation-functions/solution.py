def sigmoid(z: float) -> float:
    e = 2.7183
    result = 1 / (1+(e**(z*-1)))
    return round(result,4)

def tanh(x: float) -> float:
    e = 2.71828
    return ((e**x)-e**(x*-1))/((e**x)+e**(x*-1))

def relu(x:float) -> float:
    return 1 if x > 0 else 0

def activation_derivatives(x: float) -> dict[str, float]:
    sigmoid_ = sigmoid(x)*(1-sigmoid(x))
    tanh_ = 1-tanh(x)**2
    relu_ = relu(x)
    return {'sigmoid': sigmoid_, 'tanh': tanh_, 'relu': relu_}