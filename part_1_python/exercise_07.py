def second_largest(arr):
    max_value = -1000000
    smax_value = -1000000
    for i in arr:
        if(i > max_value):
            smax_value = max_value
            max_value = i
        elif(i > smax_value and i < max_value):
            smax_value = i
    if(smax_value == -1000000):
        return None
    return smax_value

arr = list(map(int, input("Nhập danh sách số nguyên (cách nhau bằng dấu cách): ").split()))

ans = second_largest(arr)
if ans is not None:
    print(f"Danh sách {arr} -> Số lớn thứ hai là: {ans}")
else:
    print(f"Danh sách {arr} -> Không có số lớn thứ hai.")



