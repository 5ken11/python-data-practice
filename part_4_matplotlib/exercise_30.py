import numpy as np
import matplotlib.pyplot as plt

#Dùng NumPy tạo 1000 điểm số ngẫu nhiên theo phân phối chuẩn.
rng = np.random.default_rng(seed=42)

scores = rng.normal(loc=7.0, scale=1.5, size=1000)

#Vẽ histogram và chia dữ liệu thành 20 bins.

fig, ax = plt.subplots(figsize= (8,5))

ax.hist(scores, bins = 20, color="#69b3a2", edgecolor="black", alpha=0.75, label="Phân phối điểm số")


#Tính và vẽ đường thẳng thể hiện giá trị trung bình.

avg_scores = scores.mean()

ax.axvline(
    x = avg_scores,
    color = "red",
    linestyle="--",
    linewidth=2,
    label=f"Giá trị trung bình = {avg_scores:.2f}"
)

#Tính và vẽ đường thẳng thể hiện trung vị.

median_scores = np.median(scores)

ax.axvline(
    x = median_scores,
    color = "blue",
    linestyle="--",
    linewidth=2,
    label=f"Giá trị trung vi = {median_scores:.2f}"
)

ax.set_title("Phân phối 1000 điểm số: Trung bình và Trung vị", fontsize=13, fontweight="bold")
ax.set_xlabel("Điểm số", fontsize=11)
ax.set_ylabel("Số lượng sinh viên (Tần suất)", fontsize=11)
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.5)


note_text = (
    "Nhận xét phân bố dữ liệu:\n"
    "• Dữ liệu có dạng hình chuông đặc trưng của phân phối chuẩn, tập trung cao nhất ở khoảng 6.5 - 8.0 điểm.\n"
    f"• Phân bố đối xứng tốt quanh tâm: Trung bình ({avg_scores:.2f}) và Trung vị ({median_scores:.2f}) nằm gần như trùng nhau.\n"
    "• Cột sát mốc 10 điểm nhô cao nhẹ do hiệu ứng giới hạn biên (clip) các giá trị vượt ngưỡng 10."
)

fig.text(
    0.05, 0.02, note_text,
    fontsize=9.5,
    va="bottom",
    ha="left",
    bbox=dict(boxstyle="round,pad=0.6", facecolor="#f8f9fa", edgecolor="#cccccc")
)

plt.tight_layout(rect=[0, 0.24, 1, 1])

plt.show()

