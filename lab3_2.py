import numpy as np
import matplotlib.pyplot as plt

# Параметры
tau = 0.9  # N = 9

# 1. Переходная характеристика h(t)
t = np.linspace(0, 2, 1000)
h = np.where(t >= tau, 1, 0)

plt.figure(figsize=(15, 10))

plt.subplot(2, 3, 1)
plt.plot(t, h)
plt.title('Переходная характеристика h(t)')
plt.xlabel('Время, с')
plt.ylabel('h(t)')
plt.grid(True)
plt.ylim(-0.1, 1.1)
plt.xlim(0, 2)

# 2. АЧХ
omega = np.logspace(-1, 2, 1000)
A = np.ones_like(omega)

plt.subplot(2, 3, 2)
plt.semilogx(omega, A)
plt.title('АЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('A(ω)')
plt.grid(True)
plt.ylim(0, 1.2)

# 3. ФЧХ
phi = -tau * omega

plt.subplot(2, 3, 3)
plt.semilogx(omega, np.degrees(phi))
plt.title('ФЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('φ(ω), градусы')
plt.grid(True)

# 4. АФХ
real = np.cos(tau * omega)
imag = -np.sin(tau * omega)

plt.subplot(2, 3, 4)
plt.plot(real, imag)
plt.title('АФХ')
plt.xlabel('Re')
plt.ylabel('Im')
plt.grid(True)
plt.axis('equal')

# 5. ЛАЧХ
L = np.zeros_like(omega)

plt.subplot(2, 3, 5)
plt.semilogx(omega, L)
plt.title('ЛАЧХ')
plt.xlabel('Частота, рад/с')
plt.ylabel('L(ω), дБ')
plt.grid(True)
plt.ylim(-5, 5)

plt.tight_layout()
plt.show()

# Дополнительно: покажем изменение фазы в радианах
plt.figure(figsize=(10, 4))
plt.semilogx(omega, phi)
plt.title('ФЧХ (в радианах)')
plt.xlabel('Частота, рад/с')
plt.ylabel('φ(ω), рад')
plt.grid(True)
plt.show()