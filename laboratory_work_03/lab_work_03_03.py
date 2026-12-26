"""Лабораторная работа № 3, задание 3. Вычисление суммы ряда."""
from series import series


def main():
    try:
        x_beg = float(input("Введите Xbeg = "))
        x_end = float(input("Введите Xend = "))
        dx = float(input("Введите Dx = "))
        eps = float(input("Введите Eps = "))
    except ValueError:
        print("Ошибка: требуется число")
        return
    if dx <= 0 or eps <= 0 or x_end < x_beg:
        print("Ошибка: нужно Dx > 0, Eps > 0 и Xend >= Xbeg")
        return
    line = "+---------+------------+------------+-----+"
    print("Таблица значений функции 1/(x+3), вычисленной рядом")
    print(line, "|    X    |  Сумма ряда|   1/(x+3)  |  N  |", line, sep="\n")
    steps = int((x_end - x_beg) / dx + 1e-9)
    for i in range(steps + 1):
        x = x_beg + i * dx
        if not -3 < x < 1:
            print(f"| {x:7.2f} |    ряд расходится       |  -  |")
            continue
        total, count = series(x, eps)
        print(f"| {x:7.2f} | {total:10.6f} | {1 / (x + 3):10.6f} | {count:3} |")
    print(line)


if __name__ == "__main__":
    main()
