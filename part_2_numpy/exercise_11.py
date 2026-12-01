import numpy as np


arr = np.arange(1,20)

zero_arr = np.zeros((3,3))

one_arr = np.ones((4,4))

even_arr = np.arange(2, 50, 2)

print(arr.shape)
print(arr.size)
print(arr.ndim)
print(arr.dtype)

print(zero_arr.shape)
print(zero_arr.size)
print(zero_arr.ndim)
print(zero_arr.dtype)

print(one_arr.shape)
print(one_arr.size)
print(one_arr.ndim)
print(one_arr.dtype)

print(even_arr.shape)
print(even_arr.size)
print(even_arr.ndim)
print(even_arr.dtype)