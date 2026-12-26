"""Функция и область варианта 12."""
from math import sqrt

X_MIN, X_MAX = -7.0, 3.0   # границы графика функции


def func(x):
    """Значение функции, заданной графиком; None вне [-7; 3]."""
    if x < X_MIN or x > X_MAX:
        return None
    if x < -6:
        return 2.0
    if x < -2:
        return (x + 2) / 4
    if x < 0:
        return 2 - sqrt(4 - (x + 2) ** 2)
    if x <= 2:
        return sqrt(4 - x ** 2)
    return 2 - x


def in_area(x, y, r):
    """Принадлежит ли точка (x, y) закрашенной области (граница входит)."""
    upper_left = (-r <= x <= 0 and 0 <= y <= r
                  and (x + r) ** 2 + (y - r) ** 2 >= r ** 2)
    lower_right = (0 <= x <= r and -r <= y <= 0
                   and (x - r) ** 2 + (y + r) ** 2 >= r ** 2)
    return upper_left or lower_right
