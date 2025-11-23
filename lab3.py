import random
import math
import matplotlib.pyplot as plt

# Рівномірний розподіл
def uniform(a, b):
    return a + (b - a) * random.random()

# Експоненційний розподіл
def exponential():
    U = random.random()
    return -math.log(1 - U)

# Нормальний розподіл
def normal():
    U1 = random.random()
    U2 = random.random()
    Z = math.sqrt(-2 * math.log(U1)) * math.cos(2 * math.pi * U2)
    return Z

# Генерація вибірок
uniform_sample = [uniform(0, 1) for _ in range(5000)]
exponential_sample = [exponential() for _ in range(5000)]
normal_sample = [normal() for _ in range(5000)]

# Гістограма рівномірного розподілу
plt.hist(uniform_sample, bins=50)
plt.title("Рівномірний розподіл")
plt.xlabel("Значення")
plt.ylabel("Частота")
plt.show()

# Гістограма експоненційного розподілу
plt.hist(exponential_sample, bins=50)
plt.title("Експоненційний розподіл")
plt.xlabel("Значення")
plt.ylabel("Частота")
plt.show()

# Гістограма нормального розподілу
plt.hist(normal_sample, bins=50)
plt.title("Нормальний розподіл")
plt.xlabel("Значення")
plt.ylabel("Частота")
plt.show()