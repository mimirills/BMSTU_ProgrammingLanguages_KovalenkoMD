"""Лабораторная работа № 4. Одномерные массивы. Вариант 12."""
from random import uniform

from arrays import max_abs_index, rearrange, sum_after_first_positive, to_text

N_MAX = 30


def main():
    try:
        n = int(input(f"Число элементов (1..{N_MAX}): "))
        a, b = map(float, input("Границы a b: ").split())
    except ValueError:
        print("Ошибка ввода")
        return
    if not 1 <= n <= N_MAX or a > b:
        print("Ошибка: проверьте n и границы (a <= b)")
        return
    data = [uniform(-5, 5) for _ in range(n)]
    print("Исходный массив:")
    print(to_text(data))
    k = max_abs_index(data)
    print(f"Номер максимального по модулю элемента: {k + 1} ({data[k]:.2f})")
    total = sum_after_first_positive(data)
    if total is None:
        print("Положительных элементов нет")
    else:
        print(f"Сумма элементов после первого положительного: {total:.2f}")
    print("Преобразованный массив:")
    print(to_text(rearrange(data, a, b)))


if __name__ == "__main__":
    main()
