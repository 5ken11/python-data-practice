sum = 0
sume = 0
for i in range(1,101):
    print(i, end = " ")
    sum += i
    if(i % 2 == 0):
        sume += i
print()
print(f"Tong tu 1 toi 100:{sum}")
print(f"Tong so chan tu 1 toi 100:{sume}")

print("Nhap n:")
n = int(input())

for i in range(1, 11):
    print(f"{n}x{i} = {n * i}")
