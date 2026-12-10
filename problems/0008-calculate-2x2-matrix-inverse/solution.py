def inverse_2x2(matrixa: list[list[float]]) -> list[list[float]] | None:
    a, b = matrixa[0][0], matrixa[0][1]
    c, d = matrixa[1][0], matrixa[1][1]

    det = a * d - b * c
    if det == 0:
        return None

    return [
        [d / det, -b / det],
        [-c / det, a / det],
    ]