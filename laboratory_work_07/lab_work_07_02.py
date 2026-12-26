"""Лабораторная работа № 7, задание 2. Метод Монте-Карло."""
import turtle as tr
from math import pi
from random import uniform

from figures import in_area
from plot import axes, setup, text

N_MAX = 10000


def main():
    try:
        r = float(input("Введите R = "))
        n = int(input(f"Число испытаний (1..{N_MAX}) = "))
    except ValueError:
        print("Ошибка ввода")
        return
    if r <= 0 or not 1 <= n <= N_MAX:
        print("Ошибка: R > 0, число испытаний от 1 до", N_MAX)
        return
    title = "Оценка площади фигуры методом Монте-Карло"
    # по X берём с запасом, чтобы масштабы осей были близки
    setup(-1.8 * r, 1.8 * r, -r, r, title)
    hits = 0
    for _ in range(n):
        x, y = uniform(-r, r), uniform(-r, r)
        hit = in_area(x, y, r)
        hits += hit
        tr.penup()
        tr.goto(x, y)
        tr.dot(3, "green" if hit else "lightgray")
    axes(-1.8 * r, 1.8 * r, -r, r, title)
    estimate = 4 * r * r * hits / n           # площадь квадрата * доля попаданий
    exact = 2 * r * r * (1 - pi / 4)
    error = abs(estimate - exact) / exact * 100
    lines = [f"N = {n}", f"Попаданий = {hits}", f"S (М-К) = {estimate:.4f}",
             f"S точная = {exact:.4f}", f"Погрешность = {error:.2f} %"]
    for i, value in enumerate(lines):
        text(1.1 * r, r * (0.7 - 0.12 * i), value, 12, "left")
        print(value)
    tr.update()
    tr.done()


if __name__ == "__main__":
    main()
