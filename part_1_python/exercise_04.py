scores = [7.5, 8.0, 6.5, 9.0, 5.5, 8.5, 7.0, 9.5]

print(f"Diem trung binh cua danh sach: {sum(scores)/len(scores)}")

print(f"Diem cao nhat cua danh sach: {max(scores)}")

print(f"Diem thap nhat cua danh sach: {min(scores)}")

print("Danh sach sau khi sap xep theo thu tu tang dan:")

scores.sort()

print(scores)

c = 0

for i in range(len(scores)):
    if scores[i] >= 8: c += 1

print(f"So diem tu 8 tro len: {c}")

new_scores = []
for i in range(len(scores)):
    if scores[i] >= 7: new_scores.append(scores[i])

print("new_scores: ", end = "")
print(new_scores)