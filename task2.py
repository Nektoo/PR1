import numpy as np

arr1 = np.array([1, 2, 3, 4, 5])
arr2 = np.array([[1, 2, 3], [4, 5, 6]])

print("Одномірний масив:", arr1)
print("Розмірність arr1:", arr1.ndim)

print("Двовимірний масив:\n", arr2)
print("Розмірність arr2:", arr2.ndim)

a = np.array([1, 2, 3])
b = np.array([4, 5, 6])

print("a + b =", a + b)
print("a * b =", a * b) 

arr_range = np.arange(0, 1.1, 0.1)
print("Масив с шагом 0.1:", arr_range)

x = np.array([1, 2, 3])
y = np.array([4, 5, 6])

scalar_product = np.dot(x, y)
print("Скалярний твір:", scalar_product)