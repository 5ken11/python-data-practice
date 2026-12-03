import pandas as pd


#Đọc các file bằng Pandas.
files = ["exercise_27_csv_1.csv", "exercise_27_csv_2.csv", "exercise_27_csv_3.csv"]
df_list = [pd.read_csv(f) for f in files]

#Ghép dữ liệu thành một DataFrame bằng concat().

df = pd.concat(df_list, ignore_index = True)

#Loại bỏ dòng trùng lặp nếu có.

df = df.drop_duplicates().reset_index(drop=True)

#Xuất DataFrame đã xử lý thành file CSV mới.

df.to_csv('exercise_27.csv', index=False, encoding="utf-8")



