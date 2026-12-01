import numpy as np



A = np.arange(1, 26).reshape(5, 5)

print("Phan tu hang thu 2, cot thu 3:", A[1, 2])

print("Hang thu 3 cua ma tran A:", A[2, :])

print("Cot thu 2 cua ma tran A:", A[:, 2])

print("Ma tran 3x3 o goc trai cua ma tran A:", A[:3, :3])

even_numbers = A[A % 2 == 0]
print("Cac phan tu chan trong ma tran A:", even_numbers)

