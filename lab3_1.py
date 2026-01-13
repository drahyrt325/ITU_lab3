import numpy as np
import matplotlib.pyplot as plt

# Параметры
K = 8
T = 0.8

# 1. Переходная характеристика h(t)
t = np.linspace(0, 5, 1000)
h = (K / T) * np.exp(-t / T)

plt.figure(figsize=(12, 8))

plt.subplot(2, 3, 1)
plt.plot(t, h)
plt.title('Переходная характеристика h(t)')
plt.xlabel('Время, с')
plt.ylabel('h(t)')
plt.grid(True)

# 2. АЧХ
omega = np.logspace(-2, 2, 1000)
A = K * omega / np.sqrt(1 + (T * omega)**2)

plt.subplot(2, 3, 2)
plt.semilogx(omega, A)
plt.title('АЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('A(ω)')
plt.grid(True)

# 3. ФЧХ
phi = np.pi/2 - np.arctan(T * omega)

plt.subplot(2, 3, 3)
plt.semilogx(omega, np.degrees(phi))
plt.title('ФЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('φ(ω), градусы')
plt.grid(True)

# 4. АФХ
real = (K * T * omega**2) / (1 + (T * omega)**2)
imag = (K * omega) / (1 + (T * omega)**2)

plt.subplot(2, 3, 4)
plt.plot(real, imag)
plt.title('АФХ')
plt.xlabel('Re')
plt.ylabel('Im')
plt.grid(True)
plt.axis('equal')

# 5. ЛАЧХ
L = 20 * np.log10(A)

plt.subplot(2, 3, 5)
plt.semilogx(omega, L)
plt.title('ЛАЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('L(ω), дБ')
plt.grid(True)

plt.tight_layout()
plt.show()