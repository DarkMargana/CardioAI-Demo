"""Адаптированный фрагмент CardioAI. Энергия градиента на плоскости яркости."""

import numpy as np


def gradient_energy(plane):
    # Одна характеристика выделена из функции, возвращающей набор показателей.
    # Выбор области, остальные характеристики, пороги и правила оценки исключены.
    dy, dx = np.gradient(plane)
    gradient = np.hypot(dx, dy)
    return float(np.mean(gradient ** 2))
