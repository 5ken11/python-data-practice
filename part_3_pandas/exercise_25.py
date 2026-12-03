import pandas as pd

data = {"name": ["An", "Binh", "Cuong", "Dung"],
"age": [20, None, 21, 22],"score": [8, 7, None, 9]
}
df = pd.DataFrame(data)

#Xác định vị trí các giá trị bị thiếu bằng isna().

print(df.isna())

#Đếm số giá trị thiếu trong từng cột.

print(df.isna().sum())

#Thay tuổi bị thiếu bằng tuổi trung bình.

df['age'] = df['age'].fillna(df['age'].mean())

print(df['age'])

#Thay điểm bị thiếu bằng điểm trung bình.

df['score'] = df['score'].fillna(df['score'].mean())

print(df['score'])

#Tạo một bản sao khác và xóa các dòng có dữ liệu thiếu; so sánh hai kết quả.

df2 = pd.DataFrame(data)

df2 = df2.dropna()

print("--- BẢNG GỐC (df) ---")
print(df)
print("Kích thước:", df.shape)

print("\n--- BẢN SAO ĐÃ XÓA (df_clean) ---")
print(df2)
print("Kích thước:", df2.shape)