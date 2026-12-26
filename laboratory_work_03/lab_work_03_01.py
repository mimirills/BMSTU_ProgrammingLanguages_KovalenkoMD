"""Лабораторная работа № 3, задание 1. Таблица значений функции."""
from figures import func


def main():
    try:
        x_beg = float(input("Введите Xbeg = "))
        x_end = float(input("Введите Xend = "))
        dx = float(input("Введите Dx = "))
    except ValueError:
        print("Ошибка: требуется число")
        return
    if dx <= 0 or x_end < x_beg:
        print("Ошибка: нужно Dx > 0 и Xend >= Xbeg")
        return
    line = "+----------+----------+"
    print("Таблица значений функции (вариант 12)")
    print(line, "|    X     |    Y     |", line, sep="\n")
    steps = int((x_end - x_beg) / dx + 1e-9)
    for i in range(steps + 1):
        x = x_beg + i * dx
        y = func(x)
        text = "   -    " if y is None else f"{y:8.3f}"
        print(f"| {x:8.2f} | {text} |")
    print(line)


if __name__ == "__main__":
    main()
