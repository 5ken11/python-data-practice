diem = float(input())


def check(diem):
    if diem < 0 or diem > 10:
        return "Khong hop le."
    elif diem >= 8:
        return "Gioi."
    elif diem < 8 and diem >= 6.5:
        return "Kha."
    elif diem < 6.5 and diem >= 5:
        return "Trung Binh."
    else: return "Yeu."

print(check(diem))
