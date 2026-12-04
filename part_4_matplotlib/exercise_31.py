import numpy as np
import matplotlib.pyplot as plt


rng = np.random.default_rng(seed=42)


study_hours = rng.uniform(1, 10, size=100).round(2)
noise_pos = rng.normal(loc=0, scale=0.8, size=100) 
scores_pos = np.clip(2.0 + 0.75 * study_hours + noise_pos, 0, 10).round(2)


game_hours = rng.uniform(1, 10, size=100).round(2)
noise_neg = rng.normal(loc=0, scale=0.8, size=100)
scores_neg = np.clip(9.5 - 0.75 * game_hours + noise_neg, 0, 10).round(2)


#Tính hệ số tương quan giữa hai biến.
corr_pos = np.corrcoef(study_hours, scores_pos)[0, 1]
corr_neg = np.corrcoef(game_hours, scores_neg)[0, 1]


fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))

# --- Biểu đồ 1: Tương quan dương ---
axes[0].scatter(study_hours, scores_pos, color="#1f77b4", alpha=0.75, edgecolors="k", label="Sinh viên")
m1, b1 = np.polyfit(study_hours, scores_pos, 1)  # Tính hệ số góc và tung độ gốc đường hồi quy tuyến tính
axes[0].plot(study_hours, m1 * study_hours + b1, color="red", linewidth=2, label=f"Đường xu hướng (r = {corr_pos:.2f})")

axes[0].set_title("Tương quan dương: Giờ học vs Điểm số", fontsize=12, fontweight="bold")
axes[0].set_xlabel("Số giờ học mỗi ngày (giờ)", fontsize=10.5)
axes[0].set_ylabel("Điểm số", fontsize=10.5)
axes[0].set_ylim(0, 10.5)
axes[0].grid(True, linestyle="--", alpha=0.5)
axes[0].legend()

# --- Biểu đồ 2: Tương quan âm ---
axes[1].scatter(game_hours, scores_neg, color="#ff7f0e", alpha=0.75, edgecolors="k", label="Sinh viên")
m2, b2 = np.polyfit(game_hours, scores_neg, 1)
axes[1].plot(game_hours, m2 * game_hours + b2, color="darkred", linewidth=2, label=f"Đường xu hướng (r = {corr_neg:.2f})")

axes[1].set_title("Tương quan âm: Giờ chơi game vs Điểm số", fontsize=12, fontweight="bold")
axes[1].set_xlabel("Số giờ chơi game mỗi ngày (giờ)", fontsize=10.5)
axes[1].set_ylabel("Điểm số", fontsize=10.5)
axes[1].set_ylim(0, 10.5)
axes[1].grid(True, linestyle="--", alpha=0.5)
axes[1].legend()

plt.tight_layout()
plt.show()