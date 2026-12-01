import numpy as np

A = np.array([
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12]
])

b = np.array([2, 4, 6, 8])

S1 = A + b

print(S1)

c = np.array([1, 2, 3])

S2 = A + c.reshape(3, 1)

print(S2)