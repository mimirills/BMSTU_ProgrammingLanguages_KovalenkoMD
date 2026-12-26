"""Лабораторная работа № 7, задание 1. График функции варианта 12."""
import turtle as tr

from figures import X_MAX, X_MIN, func
from plot import axes, curve, setup

POINTS = 1000


def main():
    title = "Функция, заданная графически (вариант 12)"
    y_min, y_max = -1.0, 2.0
    setup(X_MIN, X_MAX, y_min, y_max, title)
    axes(X_MIN, X_MAX, y_min, y_max, title)
    points = []
    previous = None
    for i in range(POINTS + 1):
        x = X_MIN + (X_MAX - X_MIN) * i / POINTS
        y = func(x)
        if previous is not None and abs(y - previous) > 1:
            points.append(None)            # разрыв в точке x = -6
        points.append((x, y))
        previous = y
    curve(points)
    tr.update()
    tr.done()


if __name__ == "__main__":
    main()
