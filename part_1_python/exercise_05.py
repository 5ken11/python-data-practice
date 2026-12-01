student = {"name": "Nguyen",
           "age": 19,
           "scores": [8.0, 7.5, 9.0]
           }

print("Name:" + student["name"])

print("Diem trung binh:" + str((sum(student["scores"])/len(student["scores"]))))

student["major"] = "Computer Science & Artificial Intelligence"

student["age"] = 20

def getAverage(student):
    return sum(student["scores"])/len(student["scores"])

print(f"Diem trung binh:" + str(getAverage(student= student)))