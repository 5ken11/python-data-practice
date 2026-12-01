import numpy as np

scores = np.array([7, 8, 9, 6, 5, 8, 9, 10, 7, 6])

print("Diem trung binh: ", np.mean(scores))

print("Trung vi: ", np.median(scores))

print("Do lech chuan: ", np.std(scores))

print("Gia tri lon nhat: ", np.max(scores))

print("Gia tri nho nhat: ", np.min(scores))

print("So luong diem lon hon 8:", np.sum(scores >= 8))

X_max = np.max(scores)
X_min = np.min(scores)

X_scaled = (scores - X_min) / (X_max - X_min)
print("Diem sau khi chuan hoa (0-1):", X_scaled)