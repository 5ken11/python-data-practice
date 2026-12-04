import matplotlib.pyplot as plt
import numpy as np

# Cố định seed để dữ liệu ngẫu nhiên nhất quán
np.random.seed(42)

# 1. Tạo Figure và lưới 2x2 gồm 4 vùng biểu đồ (Axes)
fig, axes = plt.subplots(nrows=2, ncols=2, figsize=(12, 8))

# Đặt tiêu đề chung cho toàn bộ Figure
fig.suptitle(
    "TỔNG HỢP 4 LOẠI BIỂU ĐỒ TRỰC QUAN HÓA DỮ LIỆU",
    fontsize=15,
    fontweight="bold",
    color="#1f2937",
)

# --- Vùng 1 (Hàng 0, Cột 0): Line Chart (Biểu đồ đường) ---
thang = ["T1", "T2", "T3", "T4", "T5", "T6"]
doanh_thu = [120, 135, 128, 150, 172, 190]

axes[0, 0].plot(thang, doanh_thu, marker="o", color="#2563eb", linewidth=2)
axes[0, 0].set_title("1. Line Chart: Xu hướng doanh thu 6 tháng", fontweight="bold")
axes[0, 0].set_xlabel("Tháng")
axes[0, 0].set_ylabel("Doanh thu (triệu VNĐ)")
axes[0, 0].grid(True, linestyle="--", alpha=0.5)

# --- Vùng 2 (Hàng 0, Cột 1): Bar Chart (Biểu đồ cột) ---
san_pham = ["Laptop", "Điện thoại", "Máy tính bảng", "Phụ kiện"]
so_luong_ban = [45, 80, 30, 65]

axes[0, 1].bar(
    san_pham,
    so_luong_ban,
    color=["#10b981", "#3b82f6", "#f59e0b", "#8b5cf6"],
    width=0.5,
)
axes[0, 1].set_title("2. Bar Chart: Số lượng bán theo danh mục", fontweight="bold")
axes[0, 1].set_xlabel("Danh mục sản phẩm")
axes[0, 1].set_ylabel("Số lượng (chiếc)")

# --- Vùng 3 (Hàng 1, Cột 0): Histogram (Biểu đồ phân phối tần suất) ---
diem_thi = np.random.normal(loc=7.2, scale=1.2, size=500)  # 500 điểm thi phân phối chuẩn

axes[1, 0].hist(diem_thi, bins=15, color="#f97316", edgecolor="black", alpha=0.8)
axes[1, 0].set_title("3. Histogram: Phân phối điểm thi (500 sinh viên)", fontweight="bold")
axes[1, 0].set_xlabel("Điểm số")
axes[1, 0].set_ylabel("Tần suất (Số sinh viên)")

# --- Vùng 4 (Hàng 1, Cột 1): Scatter Plot (Biểu đồ phân tán) ---
gio_hoc = np.random.uniform(1, 10, 60)
diem_dat_duoc = 4.0 + 0.55 * gio_hoc + np.random.normal(0, 0.5, 60)

axes[1, 1].scatter(gio_hoc, diem_dat_duoc, color="#dc2626", alpha=0.75, edgecolors="k")
axes[1, 1].set_title("4. Scatter Plot: Tương quan Giờ học & Điểm số", fontweight="bold")
axes[1, 1].set_xlabel("Số giờ tự học / tuần")
axes[1, 1].set_ylabel("Điểm tổng kết")
axes[1, 1].grid(True, linestyle=":", alpha=0.5)

# 2. Điều chỉnh khoảng cách giữa các biểu đồ để tránh chồng lấn chữ/nhãn
plt.tight_layout(rect=[0, 0, 1, 0.94])  # Chừa 6% khoảng trống phía trên cho suptitle

# Hiển thị biểu đồ
plt.show()