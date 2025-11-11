import numpy as np
import matplotlib.pyplot as plt
from matplotlib import animation

# === Параметры кривой сердца ===
t = np.linspace(0, 2 * np.pi, 400)
x0 = 16 * np.sin(t)**3
y0 = (13 * np.cos(t) - 5 * np.cos(2*t) - 2 * np.cos(3*t) - np.cos(4*t))

# Масштабируем (уменьшаем) сердце
x0 = x0 / 17
y0 = y0 / 17

# === Настройки окна ===
fig, ax = plt.subplots(figsize=(6, 6))
ax.set_aspect('equal')
ax.axis('off')

# Создаём форму сердца (красное)
heart = ax.fill(x0, y0, color='red')[0]

# Ограничения по осям, чтобы сердце не вылезало
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-1.5, 1.5)

# === Анимация ===
def update(frame):
    # Сердце "пульсирует"
    scale = 1 + 0.12 * np.sin(frame * 0.3)
    # Лёгкое "покачивание"
    angle = 0.02 * np.sin(frame * 0.2)
    cosA, sinA = np.cos(angle), np.sin(angle)
    
    x = x0 * scale
    y = y0 * scale
    
    # Немного вращаем для естественности
    xr = x * cosA - y * sinA
    yr = x * sinA + y * cosA
    
    heart.set_xy(np.column_stack([xr, yr]))
    return (heart,)

# === Запуск анимации ===
anim = animation.FuncAnimation(fig, update, frames=200, interval=30, blit=True)
plt.show()
