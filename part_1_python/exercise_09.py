danh_sach_sv = [
    {"ten": "Nguyễn Văn An", "diem": 8.5},
    {"ten": "Trần Thị Bình", "diem": 7.0},
    {"ten": "Lê Hoàng Cường", "diem": 9.2},
    {"ten": "Phạm Minh Dung", "diem": 6.5},
    {"ten": "Võ Thị Em", "diem": 8.0},
]

print("--- DANH SÁCH SINH VIÊN ---")
for i in danh_sach_sv:
    print(f"Họ tên: {i['ten']}, Điểm: {i['diem']}")

print("\n--- SINH VIÊN CÓ ĐIỂM CAO NHẤT ---")
max_diem = max(i['diem'] for i in danh_sach_sv)
sv_max = [i for i in danh_sach_sv if i['diem'] == max_diem]

for i in sv_max:
    print(f"Họ tên: {i['ten']}, Điểm: {i['diem']}")

tong_diem = sum(i['diem'] for i in danh_sach_sv)
avg_diem = tong_diem / len(danh_sach_sv)
print(f"\nĐiểm trung bình của lớp: {avg_diem:.2f}")

sv_tu_8_tro_len = [i for i in danh_sach_sv if i['diem'] >= 8.0]

print("\n--- SINH VIÊN CÓ ĐIỂM TỪ 8 TRỞ LÊN ---")
for sv in sv_tu_8_tro_len:
    print(f"- {sv['ten']}: {sv['diem']} điểm")