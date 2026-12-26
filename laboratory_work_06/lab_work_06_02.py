"""Лабораторная работа № 6. Программа работы № 4 с вводом-выводом в файлы.

Входной файл: первая строка - границы a b, далее элементы массива.
"""
from pathlib import Path

from arrays import max_abs_index, rearrange, sum_after_first_positive, to_text

FOLDER = Path(__file__).parent


def main():
    try:
        with open(FOLDER / "lab_06_02_in.txt", encoding="utf-8") as source:
            a, b = map(float, source.readline().split())
            data = [float(word) for word in source.read().split()]
        if not data or a > b:
            raise ValueError("пустой массив или a > b")
        total = sum_after_first_positive(data)
        k = max_abs_index(data)
        with open(FOLDER / "lab_06_02_out.txt", "w", encoding="utf-8") as target:
            print("Исходный массив:", to_text(data), sep="\n", file=target)
            print(f"Номер максимального по модулю: {k + 1}", file=target)
            print("Сумма после первого положительного:",
                  "нет положительных" if total is None else f"{total:.2f}",
                  file=target)
            print("Преобразованный массив:", to_text(rearrange(data, a, b)),
                  sep="\n", file=target)
    except (OSError, ValueError) as error:
        print("Ошибка:", error)
        return
    print("Результат записан в lab_06_02_out.txt")


if __name__ == "__main__":
    main()
