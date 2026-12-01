numbers = [1, 2, 2, 3, 1, 4, 2, 5, 3, 1]

ncount = {}

for n in numbers:
    if n in ncount:
        ncount[n] += 1
    else:
        ncount[n] = 1

extract_max = max(ncount.values())

for n in ncount:
    if ncount[n] == extract_max:
        print(f"Số {n} xuất hiện nhiều nhất với {extract_max} lần.")
