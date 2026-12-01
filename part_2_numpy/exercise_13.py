import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[5, 6], [7, 8]])

print("Cong hai ma tran A va B:")
print(A + B)

print("Tru hai ma tran A va B:")
print(A - B)

print("Nhan tung phan tu cua hai ma tran A va B:")
print(A * B)

print("Nhan ma tran A va B:")
print(A @ B)

print("Ma tran chuyen vi cua A:")
print(A.T)

print("Dinh thuc cua A:")
print(np.linalg.det(A))

