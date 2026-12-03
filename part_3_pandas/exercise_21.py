import pandas as pd

df = pd.read_csv('students.csv')

#Hiển thị 5 dòng đầu và 3 dòng cuối.
print(df.head())

print(df.tail(3))

#Kiểm tra số hàng và số cột.

print(f"Số hàng: {df.shape[0]}, Số cột: {df.shape[1]}")

#Kiểm tra kiểu dữ liệu và thông tin tổng quan bằng info().

print(df.info())

#Sử dụng describe() để xem thống kê mô tả.

print(df.describe())