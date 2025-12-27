import numpy as np
import matplotlib.pyplot as plt

# Data
x = np.array([2, 4, 6, 8, 10])
y = np.array([20, 35, 45, 55, 70])

# Regresi Linear
n = len(x)
b = (n*np.sum(x*y) - np.sum(x)*np.sum(y)) / (n*np.sum(x**2) - (np.sum(x))**2)
a = (np.sum(y) - b*np.sum(x)) / n

# Prediksi
y_pred = a + b*x

# Output
print("Intercept (a):", a)
print("Slope (b):", b)

# Plot
plt.scatter(x, y, label='Data Asli')
plt.plot(x, y_pred, label='Garis Regresi')
plt.xlabel("Biaya Iklan")
plt.ylabel("Penjualan")
plt.legend()
plt.show()