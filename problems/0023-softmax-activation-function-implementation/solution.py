import math

def softmax(scores: list[float]) -> list[float]:
    max_ = max(scores)
    a = [2.718**(x-max_) for x in scores]
    result = [x/sum(a) for x in a]
    return result
