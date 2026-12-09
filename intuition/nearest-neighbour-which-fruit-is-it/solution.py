def classify(point, known_points, labels):
    min_ = ((point[0]-known_points[0][0])**2+(point[1]-known_points[0][1])**2)**0.5
    idx = 0
    print(point,known_points,labels)
    for i in range(len(known_points)):
        d = ((point[0]-known_points[i][0])**2+(point[1]-known_points[i][1])**2)**0.5
        if d < min_:
            min_ = d
            idx = i
    return labels[idx]
