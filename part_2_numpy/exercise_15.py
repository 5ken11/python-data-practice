import numpy as np

arr = np.random.randint(0, 100, size=(1000,))
print(arr)

print("Trung binh du lieu:", np.mean(arr))

print("Phuong sai du lieu: ", np.var(arr))

print("So luong gia tri lon hon 50:", np.sum(arr > 50))

print("10 gia tri lon nhat trong du lieu:", np.sort(arr)[-10:])

arr100_100 = np.random.randint(0, 100, size=(100, 100))

print(arr100_100)