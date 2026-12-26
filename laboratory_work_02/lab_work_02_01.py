"""Лабораторная работа № 2, задание 1. Функция, заданная графиком."""
from figures import func


def main():
    try:
        x = float(input("Введите значение X = "))
    except ValueError:
        print("Ошибка: требуется число")
        return
    y = func(x)
    if y is None:
        print(f"X = {x:.2f}  функция не определена")
    else:
        print(f"X = {x:.2f}  Y = {y:.4f}")


if __name__ == "__main__":
    main()
