def softmax(scores: list[float]) -> list[float]:
    max_ = max(scores)
    a = [2.718**(x-max_) for x in scores]
    result = [round(x/sum(a),4) for x in a]
    return result

def softmax_derivative(x: list[float]) -> list[list[float]]:
    n = len(x)
    x = softmax(x)
    m = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j:
                m[i][j] = x[i]*(1-x[i])
            else:
                m[i][j] = -x[i]*x[j]
    return m
