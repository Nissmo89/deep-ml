def together(xs, ys):
    x_mean = sum(xs) / len(xs)
    y_mean = sum(ys) / len(ys)

    numerator = sum(
        (x - x_mean) * (y - y_mean)
        for x, y in zip(xs, ys)
    )

    x_squared = sum((x - x_mean)**2 for x in xs)
    y_squared = sum((y - y_mean)**2 for y in ys)

    denominator = (x_squared * y_squared)**0.5

    if denominator == 0:
        raise ValueError("Correlation is undefined")

    return numerator / denominator