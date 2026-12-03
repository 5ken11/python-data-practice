import pandas as pd

df = pd.read_csv('students.csv')

#Lấy riêng cột name.

print(df['Name'])

#Lấy hai cột math và physics.

print(df[['math' ,'physics']])

#Lấy 3 sinh viên đầu tiên.

print(df.head(3))

#Lọc sinh viên có điểm math lớn hơn hoặc bằng 8.

print(df[df['math'] >= 8])

#Lọc sinh viên có age lớn hơn hoặc bằng 21 và programming lớn hơn hoặc bằng 8.

print(df[(df['age'] > 20) & (df['programming'] >= 8)])

#Thực hiện ít nhất một yêu cầu bằng loc[] và một yêu cầu bằng iloc[].

print(df.loc[df['age'] > 20, ['Name', 'age', 'programming']])

print(df.iloc[0:3, [0, 1, 2]])
