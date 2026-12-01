import numpy as np

cac_so_chieu = [3, 5, 10]

np.random.seed(42)

for n in cac_so_chieu:
    
    u = np.random.randint(1, 10, size=n)
    v = np.random.randint(1, 10, size=n)

    tich_dot = np.dot(u, v)
    tich_at = u @ v


    giong_nhau = np.isclose(tich_dot, tich_at)

    print(f"=== VECTOR {n} PHẦN TỬ ===")
    print(f"u = {u}")
    print(f"v = {v}")
    print(f"-> Kết quả np.dot(u, v): {tich_dot}")
    print(f"-> Kết quả u @ v:        {tich_at}")
    print(f"-> Hai kết quả bằng nhau? {giong_nhau}\n")