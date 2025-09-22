import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-10, 10, 400)
y = x**2

plt.figure(figsize=(8,5))
plt.plot(x, y, label='y = x^2', color='blue')

plt.xlabel('x')
plt.ylabel('y')
plt.title('Графік змінної y = x^2')
plt.grid(True)
plt.legend()
plt.show()


y2 = x**3
plt.figure(figsize=(8,5))
plt.plot(x, y, label='y = x^2', color='blue')
plt.plot(x, y2, label='y = x^3', color='red')
plt.xlabel('x')
plt.ylabel('y')
plt.title('Кілька кривих на одному графіку')
plt.grid(True)
plt.legend()
plt.show()


data = np.random.randn(1000)
plt.figure(figsize=(8,5))
plt.hist(data, bins=20, color='green', edgecolor='black')
plt.xlabel('Значення')
plt.ylabel('Частота')
plt.title('Гістограма випадкових значень')
plt.show()