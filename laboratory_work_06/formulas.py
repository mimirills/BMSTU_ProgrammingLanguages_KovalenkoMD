"""Лабораторная работа № 1. Линейные программы. Вариант 12.

z1 = sin4a / (1 + cos4a) * cos2a / (1 + cos2a)
z2 = ctg(3*pi/2 - a)
"""
from math import sin, cos, tan, pi

EPS = 1e-9


def calc_z1(a):
    """Значение z1 или None, если знаменатель равен нулю."""
    d1 = 1 + cos(4 * a)
    d2 = 1 + cos(2 * a)
    if abs(d1) < EPS or abs(d2) < EPS:
        return None
    return sin(4 * a) / d1 * cos(2 * a) / d2


def calc_z2(a):
    """Значение z2 = ctg(x) = cos(x) / sin(x) или None."""
    x = 3 * pi / 2 - a
    if abs(sin(x)) < EPS:
        return None
    return cos(x) / sin(x)


def show(value):
    return "не определено" if value is None else f"{value:.6f}"


def main():
    try:
        a = float(input("Введите угол a в радианах: "))
    except ValueError:
        print("Ошибка: требуется вещественное число")
        return
    print(f"z1 = {show(calc_z1(a))}")
    print(f"z2 = {show(calc_z2(a))}")
    print(f"tg(a) для проверки = {tan(a):.6f}")


if __name__ == "__main__":
    main()
