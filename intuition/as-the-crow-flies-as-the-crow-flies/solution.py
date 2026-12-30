def distance(a, b):
    distance = 0
    for u,v in zip(a,b):
        distance += (u-v)**2
    return distance**0.5
