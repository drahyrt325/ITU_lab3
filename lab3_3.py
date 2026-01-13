import numpy as np
import matplotlib.pyplot as plt

# Параметры
k1 = 2
k = 3

# 1. Численное решение дифференциального уравнения
t = np.linspace(0, 10, 1000)
x = np.sin(t)  # входной сигнал
# Решение: y(t) = -3cos(t) - 2sin(t) + 2t + 3
y = -3*np.cos(t) - 2*np.sin(t) + 2*t + 3

plt.figure(figsize=(16, 12))

# 1.1 Входной и выходной сигналы
plt.subplot(2, 3, 1)
plt.plot(t, x, 'b-', label='Вход x(t) = sin(t)')
plt.plot(t, y, 'r-', label='Выход y(t)')
plt.title('Численное решение дифференциального уравнения')
plt.xlabel('Время, с')
plt.ylabel('Амплитуда')
plt.legend()
plt.grid(True)

# 2. Переходная характеристика
t_h = np.linspace(0, 5, 1000)
h = t_h**2 + 3*t_h

plt.subplot(2, 3, 2)
plt.plot(t_h, h)
plt.title('Переходная характеристика h(t)')
plt.xlabel('Время, с')
plt.ylabel('h(t)')
plt.grid(True)

# 3. АЧХ
omega = np.logspace(-1, 2, 1000)
A = np.sqrt(9*omega**2 + 4) / omega**2

plt.subplot(2, 3, 3)
plt.semilogx(omega, A)
plt.title('АЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('A(ω)')
plt.grid(True)

# 4. ФЧХ
phi = -np.pi + np.arctan(3*omega/2)

plt.subplot(2, 3, 4)
plt.semilogx(omega, np.degrees(phi))
plt.title('ФЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('φ(ω), градусы')
plt.grid(True)

# 5. АФХ
real = -2 / omega**2
imag = -3 / omega

plt.subplot(2, 3, 5)
plt.plot(real, imag)
plt.title('АФХ')
plt.xlabel('Re')
plt.ylabel('Im')
plt.grid(True)
plt.axis('equal')

# 6. ЛАЧХ
L = 10*np.log10(9*omega**2 + 4) - 40*np.log10(omega)

plt.subplot(2, 3, 6)
plt.semilogx(omega, L)
plt.title('ЛАЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('L(ω), дБ')
plt.grid(True)

plt.tight_layout()
plt.show()

# Дополнительно: нули и полюса
print("Нули передаточной функции: p = -2/3 = -0.6667")
print("Полюса передаточной функции: p1 = 0, p2 = 0 (двойной полюс)")