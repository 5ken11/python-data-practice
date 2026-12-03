import pandas as pd

#Tạo DataFrame thứ hai chứa mã sinh viên và ngành học.

df = pd.read_csv('students.csv')

data_info = {
    "Name": ["An", "Binh", "Cuong", "Dung", "Huy", "Lan", "Minh"],
    "student_id": ["SV01", "SV02", "SV03", "SV04", "SV05", "SV06", "SV07"],
    "major": [
        "CNTT",
        "Kinh tế",
        "Khoa học dữ liệu",
        "Marketing",
        "Kỹ thuật phần mềm",
        "Trí tuệ nhân tạo",
        "Hệ thống thông tin"
    ]
}

df_info = pd.DataFrame(data_info)
print(df_info)

#Kết hợp hai DataFrame theo khóa chung bằng merge().

df_merge = pd.merge(df, df_info, on = "Name")

print("Sau khi ket hop 2 DataFrame:")
print(df_merge)

#Thử các kiểu kết hợp inner, left và outer.

df_merge_inner = pd.merge(df, df_info, how = 'inner')

print("Inner Merge:")
print(df_merge_inner)

df_merge_left = pd.merge(df, df_info, how = 'left')

print("Left Merge:")
print(df_merge_left)

df_merge_outer = pd.merge(df, df_info, how = 'outer')

print("Outer Merge:")
print(df_merge_outer)

#Giải thích sự khác nhau giữa các kiểu kết hợp.

print("inner: chỉ lấy phần chung \nleft: giữ nguyên bảng trái \nright: giữ nguyên bảng phải \nouter: lấy tất cả từ 2 bảng (thiếu điền NaN)")