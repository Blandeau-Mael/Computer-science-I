import Statlib

data = [
    [1, 2, 3, 4, 5],
    [1, 2, 3, 4, 5],
    [6, 3, 6.3, 7, 9]
]

mean = Statlib.mean(data)
distances = Statlib.distance_matrix(data)

print(mean, distances)