name = "Nguyen Van A"
age = 19
height = 1.78
weight = 70

print(f"Name:{name}\nAge:{age}\nHeight:{height}\nWeight:{weight}")

def BMI(w, h):
    return w/(h ** 2)

print(f"BMI:{BMI(weight, height): .2f}")