import pandas as pd

df = pd.read_csv('students.csv')

#Tạo cột average là điểm trung bình của ba môn math, physics và programming.

df['avg'] = df[['math', 'physics', 'programming']].mean(axis=1)

#Tạo cột result: Pass nếu average lớn hơn hoặc bằng 5, ngược lại là Fail.

df['result'] = df['avg'].apply(lambda x: 'Pass' if x >= 5 else 'Fail')

#Sắp xếp sinh viên theo average giảm dần.

df.sort_values(by='avg', ascending=False, inplace=True)

#Tìm sinh viên có average cao nhất.

top_student = df.iloc[0]

print("Sinh viên có điểm trung bình cao nhất:")
print(top_student[['Name', 'avg']])

#Đếm số sinh viên Pass và Fail.

count_pass = df[df['result'] == 'Pass'].shape[0]
count_fail = df[df['result'] == 'Fail'].shape[0]

print(f"Số sinh viên Pass: {count_pass}")
print(f"Số sinh viên Fail: {count_fail}")