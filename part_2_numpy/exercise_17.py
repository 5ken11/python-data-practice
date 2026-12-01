import numpy as np

A = np.array([[1.2, 5.3, 3.1, 4.8, 2.9], 
              [2.5, 3.7, 1.9, 4.2, 5.6], 
              [4.1, 2.8, 3.5, 1.7, 5.4], 
              [3.6, 4.9, 2.2, 5.1, 1.8], 
              [5.7, 1.4, 4.6, 2.3, 3.9]])

B = np.array([[2.1, 4.5, 3.8, 1.9, 5.2],
                [3.4, 2.7, 5.1, 4.3, 1.6],
                [1.8, 5.6, 2.4, 3.7, 4.9],
                [4.2, 1.3, 5.7, 2.6, 3.1],
                [5.9, 3.2, 1.5, 4.8, 2.7]])

print("Khoang cach euclidean giua hai ma tran A va B:", np.linalg.norm(A - B))


def euclidean_distance(u, v):
    u = np.array(u, dtype=float)
    v = np.array(v, dtype=float)

    if u.shape != v.shape:
        raise ValueError("Hai vector phải có cùng kích thước!")

    return np.linalg.norm(u - v)

cac_cap_vector = [
    ([1, 2], [4, 6]),
    ([-1, 0, 5], [2, -4, 5]),
    ([3.5, 7.2, -1.0], [3.5, 7.2, -1.0]),
    ([1.0, 2.0, 3.0, 4.0], [2.0, 4.0, 6.0, 8.0]),
]

for u, v in cac_cap_vector:
    try:
        distance = euclidean_distance(u, v)
        print(f"Khoang cach euclidean giua {u} va {v}: {distance}")
    except ValueError as e:
        print(f"Loi: {e}")