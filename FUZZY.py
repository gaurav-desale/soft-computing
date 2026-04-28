import numpy as np

class FuzzyNumber:
    def __init__(self, value, mf):   # mf = member function
        self.value = value
        self.mf = np.clip(mf, 0, 1)

def addition(a, b):
    return FuzzyNumber(a.value + b.value,
                       np.minimum(a.mf, b.mf))

def subtraction(a, b):
    return FuzzyNumber(a.value - b.value,
                       np.minimum(a.mf, b.mf))

def multiplication(a, b):
    return FuzzyNumber(a.value * b.value,
                       a.mf * b.mf)

def division(a, b):
    if b.value == 0:
        raise ValueError("Division by zero is undefined.")

    return FuzzyNumber(a.value / b.value,
                       a.mf * b.mf)

a = FuzzyNumber(5, np.array([0, 0.4, 0.8, 1, 0.6, 0.2, 0]))
b = FuzzyNumber(3, np.array([0, 0.2, 0.6, 1, 0.4, 0, 0]))

print("Addition:", addition(a, b).value)
print("Subtraction:", subtraction(a, b).value)
print("Multiplication:", multiplication(a, b).value)
print("Division:", division(a, b).value)