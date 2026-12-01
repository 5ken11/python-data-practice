class SinhVien:
    """Lớp đại diện cho một đối tượng sinh viên."""

    def __init__(self, ma_sv, ho_ten, diem_tb):
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.diem_tb = diem_tb

    def __str__(self):
        return f"{self.ma_sv:<10} | {self.ho_ten:<25} | {self.diem_tb:>10.2f}"


class QuanLySinhVien:
    """Lớp quản lý danh sách và các thao tác trên sinh viên."""

    def __init__(self):
        # Khởi tạo sẵn một vài dữ liệu mẫu
        self.danh_sach_sv = [
            SinhVien("SV01", "Nguyễn Văn An", 8.5),
            SinhVien("SV02", "Trần Thị Bình", 7.8),
        ]

    def kiem_tra_ma_ton_tai(self, ma_sv):
        """Kiểm tra mã sinh viên đã tồn tại hay chưa (không phân biệt hoa thường)."""
        for sv in self.danh_sach_sv:
            if sv.ma_sv.lower() == ma_sv.lower():
                return True
        return False

    def them_sinh_vien(self):
        """Phương thức thêm sinh viên mới."""
        print("\n--- THÊM SINH VIÊN MỚI ---")
        while True:
            ma_sv = input("Nhập mã sinh viên: ").strip()
            if not ma_sv:
                print("Mã sinh viên không được để trống!")
            elif self.kiem_tra_ma_ton_tai(ma_sv):
                print(f"Lỗi: Mã sinh viên '{ma_sv}' đã tồn tại. Vui lòng nhập mã khác!")
            else:
                break

        ho_ten = input("Nhập họ và tên: ").strip()

        while True:
            try:
                diem_tb = float(input("Nhập điểm trung bình (0 - 10): "))
                if 0 <= diem_tb <= 10:
                    break
                print("Điểm phải nằm trong khoảng từ 0 đến 10!")
            except ValueError:
                print("Vui lòng nhập một số hợp lệ!")

        sv_moi = SinhVien(ma_sv, ho_ten, diem_tb)
        self.danh_sach_sv.append(sv_moi)
        print(f"=> Đã thêm thành công sinh viên: {ho_ten}")

    def xoa_sinh_vien(self):
        """Phương thức xóa sinh viên theo mã."""
        print("\n--- XÓA SINH VIÊN ---")
        if not self.danh_sach_sv:
            print("Danh sách trống, không có dữ liệu để xóa.")
            return

        ma_sv = input("Nhập mã sinh viên cần xóa: ").strip()
        for i, sv in enumerate(self.danh_sach_sv):
            if sv.ma_sv.lower() == ma_sv.lower():
                sv_bi_xoa = self.danh_sach_sv.pop(i)
                print(f"=> Đã xóa sinh viên: {sv_bi_xoa.ho_ten} ({sv_bi_xoa.ma_sv})")
                return

        print(f"Không tìm thấy sinh viên có mã '{ma_sv}'.")

    def tim_kiem_theo_ten(self):
        """Phương thức tìm kiếm sinh viên theo từ khóa trong họ tên."""
        print("\n--- TÌM KIẾM SINH VIÊN ---")
        if not self.danh_sach_sv:
            print("Danh sách trống.")
            return

        tu_khoa = input("Nhập tên sinh viên cần tìm: ").strip().lower()
        ket_qua = [sv for sv in self.danh_sach_sv if tu_khoa in sv.ho_ten.lower()]

        if ket_qua:
            print(f"Tìm thấy {len(ket_qua)} sinh viên phù hợp:")
            self.in_bang_du_lieu(ket_qua)
        else:
            print(f"Không tìm thấy sinh viên nào có tên chứa '{tu_khoa}'.")

    def in_bang_du_lieu(self, ds):
        """Phương thức phụ trợ in danh sách đối tượng SinhVien dạng bảng."""
        print("-" * 52)
        print(f"{'Mã SV':<10} | {'Họ và tên':<25} | {'Điểm TB':>10}")
        print("-" * 52)
        for sv in ds:
            print(sv)  # Tự động gọi phương thức __str__ của class SinhVien
        print("-" * 52)

    def hien_thi_danh_sach(self):
        """Phương thức hiển thị toàn bộ danh sách sinh viên."""
        print("\n--- DANH SÁCH SINH VIÊN ---")
        if not self.danh_sach_sv:
            print("Danh sách hiện đang trống.")
            return
        self.in_bang_du_lieu(self.danh_sach_sv)

    def chay_menu(self):
        """Phương thức điều khiển menu chính."""
        while True:
            print("\n================ MENU QUẢN LÝ ================")
            print("1. Thêm sinh viên")
            print("2. Xóa sinh viên")
            print("3. Tìm kiếm sinh viên theo tên")
            print("4. Hiển thị danh sách sinh viên")
            print("0. Thoát chương trình")
            print("==============================================")

            lua_chon = input("Chọn chức năng (0-4): ").strip()

            if lua_chon == "1":
                self.them_sinh_vien()
            elif lua_chon == "2":
                self.xoa_sinh_vien()
            elif lua_chon == "3":
                self.tim_kiem_theo_ten()
            elif lua_chon == "4":
                self.hien_thi_danh_sach()
            elif lua_chon == "0":
                print("Đã thoát chương trình. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng chọn lại từ 0 đến 4.")


# Khởi tạo đối tượng quản lý và chạy chương trình
if __name__ == "__main__":
    app = QuanLySinhVien()
    app.chay_menu()