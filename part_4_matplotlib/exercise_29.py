import matplotlib.pyplot as plt

subjects = ["Math", "Physics", "Programming", "English"]
scores = [8, 7, 9, 6]

plt.figure(figsize = (8, 5))

max_scores = max(scores)
max_subject = subjects[scores.index(max_scores)]

colors = ["#ff7f0e" if s == max_scores else "#1f77b4" for s in scores]

#Vẽ biểu đồ cột thể hiện điểm của từng môn.

bars = plt.bar(subjects, scores, color = colors, width = 0.5)

#Hiển thị giá trị trên đầu mỗi cột.

for bar in bars:
    height = bar.get_height()
    plt.text(
        bar.get_x() + bar.get_width() / 2,  # Tọa độ X ở chính giữa cột
        height + 0.2,                       # Tọa độ Y nhỉnh hơn đỉnh cột một chút
        f"{height}",                        # Nội dung hiển thị
        ha="center",                        # Căn giữa theo chiều ngang
        va="bottom",                        # Căn dưới theo chiều dọc
        fontsize=11,
        fontweight="bold"
    )

#Đặt giới hạn trục Y từ 0 đến 10.

plt.ylim(0, 10)

#Thêm tiêu đề và nhãn cho hai trục.

plt.title(f"Điểm các môn học (Cao nhất: {max_subject} - {max_scores} điểm)")
plt.xlabel("Môn học", fontsize=11)
plt.ylabel("Điểm số", fontsize=11)

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.tight_layout()
plt.show()