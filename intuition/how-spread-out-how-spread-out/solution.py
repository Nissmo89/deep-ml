def spread(values):
    average = sum(values)/len(values)
    x = sum([(i-average)**2 for i in values])/len(values)
    return x**0.5
