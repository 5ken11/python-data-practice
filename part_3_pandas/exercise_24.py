import pandas as pd

df = pd.read_csv('students.csv')

df["class"] = ["A", "A", "B", "B", "A", "B", "A"]

#Tính điểm trung bình từng môn theo từng lớp.

average_scores = df.groupby("class")[["math", "physics", "programming"]].mean()

print("Điểm trung bình từng môn theo từng lớp:")
print(average_scores)

#Tìm điểm programming cao nhất của mỗi lớp.

highest_programming_scores = df.groupby("class")["programming"].max()

print("\nĐiểm programming cao nhất của mỗi lớp:")
print(highest_programming_scores)

#Đếm số sinh viên trong mỗi lớp.

count_students = df.groupby("class").size()

print("\nSố sinh viên trong mỗi lớp:")
print(count_students)


#So sánh kết quả học tập giữa lớp A và lớp B.

comparison = df.groupby("class")[["math", "physics", "programming"]].mean()

print("\nSo sánh kết quả học tập giữa lớp A và lớp B:")
print(comparison)