"""Лабораторная работа № 2, задание 2. Попадание точки в область."""
from figures import in_area


def main():
    try:
        r = float(input("Введите R = "))
        x = float(input("Введите X = "))
        y = float(input("Введите Y = "))
    except ValueError:
        print("Ошибка: требуется число")
        return
    if r <= 0:
        print("Ошибка: R должен быть положительным")
        return
    answer = "попадает" if in_area(x, y, r) else "не попадает"
    print(f"Точка X={x:.2f} Y={y:.2f} {answer} в область")


if __name__ == "__main__":
    main()
