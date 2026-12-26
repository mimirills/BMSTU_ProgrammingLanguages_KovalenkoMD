"""Лабораторная работа № 5. Двумерные массивы и функции. Вариант 12."""
from matrix import make_matrix, shift, to_text


def main():
    try:
        rows, cols = map(int, input("Размеры матрицы (строки столбцы): ").split())
        mode = input("Режим (r - вправо, d - вниз): ").strip().lower()
        k = int(input("На сколько элементов сдвинуть: "))
        if rows < 1 or cols < 1 or k < 0:
            raise ValueError("размеры должны быть >= 1, сдвиг >= 0")
        source = make_matrix(rows, cols)
        result = shift(source, k, mode)
    except ValueError as error:
        print("Ошибка:", error)
        return
    print("Исходная матрица:", to_text(source), sep="\n")
    print("Результат:", to_text(result), sep="\n")


if __name__ == "__main__":
    main()
