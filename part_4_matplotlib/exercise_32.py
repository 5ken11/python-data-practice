import matplotlib.pyplot as plt

activities = ["Study", "Gaming", "Coding", "Entertainment"]
hours = [5, 2, 6, 3]

# 5. Xác định hoạt động chiếm nhiều thời gian nhất
total_hours = sum(hours)
max_hours = max(hours)
max_idx = hours.index(max_hours)
max_activity = activities[max_idx]
max_pct = (max_hours / total_hours) * 100

print(f"Hoạt động chiếm nhiều thời gian nhất: {max_activity} ({max_hours}/{total_hours} giờ - {max_pct:.1f}%)")

# Tách nhẹ miếng của hoạt động lớn nhất để làm nổi bật
explode = [0.08 if i == max_idx else 0 for i in range(len(activities))]
colors = ["#4e79a7", "#f28e2b", "#59a14f", "#e15759"]

fig, ax = plt.subplots(figsize=(7.5, 6))

# 1, 2 & 3. Vẽ biểu đồ tròn, hiển thị phần trăm và nhãn cho từng hoạt động
ax.pie(
    hours,
    labels=activities,
    autopct="%1.1f%%",      # Hiển thị tỷ lệ phần trăm làm tròn 1 chữ số thập phân
    startangle=90,          # Xoay góc bắt đầu từ đỉnh 12 giờ
    explode=explode,
    colors=colors,
    shadow=True,
    textprops={"fontsize": 11}
)

# 4. Đảm bảo biểu đồ có tỷ lệ khung hình tròn đều (không bị méo thành hình elip)
ax.axis("equal")

ax.set_title("Tỷ lệ thời gian dành cho các hoạt động trong ngày", fontsize=13, fontweight="bold", pad=15)

# Chèn nhận xét phía dưới biểu đồ
note_text = (
    f"Nhận xét: '{max_activity}' chiếm nhiều thời gian nhất với {max_hours}/{total_hours} giờ "
    f"(tương đương {max_pct:.1f}% tổng thời gian),\n"
    f"theo sau là 'Study' (31.2%). Nhóm học tập & lập trình chiếm tới 68.8% quỹ thời gian."
)
fig.text(
    0.5, 0.03, note_text,
    ha="center", va="bottom", fontsize=9.5,
    bbox=dict(boxstyle="round,pad=0.5", facecolor="#f8f9fa", edgecolor="#cccccc")
)

plt.tight_layout(rect=[0, 0.14, 1, 1])
plt.show()