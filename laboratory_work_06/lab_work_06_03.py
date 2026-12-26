"""Лабораторная работа № 6. Программа работы № 5 с вводом-выводом в файлы.

Входной файл: первая строка - режим (r или d) и сдвиг, далее строки матрицы.
"""
from pathlib import Path

from matrix import shift, to_text

FOLDER = Path(__file__).parent


def main():
    try:
        with open(FOLDER / "lab_06_03_in.txt", encoding="utf-8") as source:
            mode, k = source.readline().split()
            matrix = [[float(w) for w in line.split()]
                      for line in source if line.strip()]
        if not matrix or any(len(row) != len(matrix[0]) for row in matrix):
            raise ValueError("строки матрицы должны быть одной длины")
        result = shift(matrix, int(k), mode)
        with open(FOLDER / "lab_06_03_out.txt", "w", encoding="utf-8") as target:
            print("Исходная матрица:", to_text(matrix), sep="\n", file=target)
            print(f"Результат (режим {mode}, сдвиг {k}):", to_text(result),
                  sep="\n", file=target)
    except (OSError, ValueError) as error:
        print("Ошибка:", error)
        return
    print("Результат записан в lab_06_03_out.txt")


if __name__ == "__main__":
    main()
