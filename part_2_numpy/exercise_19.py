import numpy as np

# 1. Tạo mảng 2 chiều (5 mẫu quan sát, 4 biến số theo từng cột)
# Giả sử: Cột 0: Giờ học, Cột 1: Điểm thi, Cột 2: Giờ chơi game, Cột 3: Chiều cao
ten_bien = ["Giờ học", "Điểm thi", "Giờ chơi game", "Chiều cao"]

du_lieu = np.array([
    [2.0, 5.0, 5.0, 165],
    [4.0, 6.5, 4.0, 170],
    [6.0, 8.0, 2.5, 162],
    [8.0, 9.0, 1.5, 175],
    [10.0, 9.8, 0.5, 168],
])

# 2. Tính ma trận tương quan bằng np.corrcoef()
# Lưu ý: rowvar=False vì mỗi CỘT đại diện cho một biến số
ma_tran_tuong_quan = np.corrcoef(du_lieu, rowvar=False)

# 3. In ma trận tương quan
print("--- MA TRẬN TƯƠNG QUAN ---")
print(np.round(ma_tran_tuong_quan, 3))

# Xác định cặp biến có tương quan mạnh nhất (không tính đường chéo)
# Lấy giá trị tuyệt đối để xét độ mạnh (cả thuận và nghịch)
ma_tran_abs = np.abs(ma_tran_tuong_quan)
# Đặt đường chéo chính bằng -1 để loại trừ tương quan của biến với chính nó (= 1)
np.fill_diagonal(ma_tran_abs, -1)

# Tìm vị trí (hàng, cột) có giá trị tuyệt đối lớn nhất
i, j = np.unravel_index(np.argmax(ma_tran_abs), ma_tran_abs.shape)
he_so_max = ma_tran_tuong_quan[i, j]

print("\n--- CẶP BIẾN TƯƠNG QUAN MẠNH NHẤT ---")
print(f"Cặp biến: '{ten_bien[i]}' và '{ten_bien[j]}'")
print(f"Hệ số tương quan r = {he_so_max:.4f}")