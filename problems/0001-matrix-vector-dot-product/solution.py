def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    if len(a[0]) != len(b):
        return [-1]
    new_l = []

    for row in a:
        sum_ = 0

        for j in range(len(row)):
            sum_ += row[j] * b[j]

        new_l.append(sum_)

    return new_l