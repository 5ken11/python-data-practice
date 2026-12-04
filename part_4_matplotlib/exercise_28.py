import numpy as np
import matplotlib.pyplot as plt


days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
temperature = [28, 30, 29, 31, 32, 30, 27]

plt.figure(figsize = (8, 5))

#Vẽ biểu đồ đường thể hiện nhiệt độ theo ngày.

plt.plot(
    days,
    temperature,
    marker="o",             # Hiển thị điểm tròn tại mỗi ngày
    linestyle="-",          # Nét liền
    linewidth=2,            # Độ dày đường
    markersize=7,           # Kích thước điểm marker
    color="#1f77b4",        # Màu đường biểu đồ
    label="Nhiệt độ (°C)"   # Nội dung hiển thị trong chú thích (legend)
)


#Thêm tiêu đề và tên cho hai trục X, Y.

plt.title("Biểu đồ nhiệt độ trong tuần", fontsize=14, fontweight="bold")
plt.xlabel("Ngày trong tuần", fontsize=11)
plt.ylabel("Nhiệt độ (°C)", fontsize=11)

#Thêm lưới (grid) và chú thích (legend).

plt.grid(True, linestyle="--", alpha=0.6)
plt.legend(loc="best")

#Lưu biểu đồ thành file PNG.

plt.savefig("exercise_28.png", dpi=300)
plt.show()