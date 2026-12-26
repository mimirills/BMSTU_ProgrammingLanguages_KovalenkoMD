"""Лабораторная работа № 7, задание 3. График суммы ряда."""
import turtle as tr

from plot import axes, curve, setup
from series import series

EPS = 1e-3
POINTS = 500


def main():
    try:
        x_beg = float(input("Введите Xbeg (> -3) = "))
        x_end = float(input("Введите Xend (< 1) = "))
    except ValueError:
        print("Ошибка ввода")
        return
    if not -3 < x_beg < x_end < 1:
        print("Ошибка: нужно -3 < Xbeg < Xend < 1")
        return
    points = []
    for i in range(POINTS + 1):
        x = x_beg + (x_end - x_beg) * i / POINTS
        points.append((x, series(x, EPS)[0]))
    y_max = max(y for _, y in points) * 1.05
    title = "Сумма ряда для 1/(x+3), точность 0.001"
    setup(x_beg, x_end, 0, y_max, title)
    axes(x_beg, x_end, 0, y_max, title)
    curve(points, "red")
    tr.update()
    tr.done()


if __name__ == "__main__":
    main()
