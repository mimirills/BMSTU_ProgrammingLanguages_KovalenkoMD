"""Лабораторная работа № 3, задание 2. Десять выстрелов по мишени."""
from random import uniform

from figures import in_area

SHOTS = 10


def main():
    try:
        r = float(input("Введите R = "))
    except ValueError:
        print("Ошибка: требуется число")
        return
    if r <= 0:
        print("Ошибка: R должен быть положительным")
        return
    hits = 0
    print("  №        X        Y   Результат")
    for number in range(1, SHOTS + 1):
        x, y = uniform(-r, r), uniform(-r, r)
        hit = in_area(x, y, r)
        hits += hit
        print(f"{number:3} {x:8.3f} {y:8.3f}   {'Yes' if hit else 'No'}")
    print(f"Попаданий: {hits} из {SHOTS}")


if __name__ == "__main__":
    main()
