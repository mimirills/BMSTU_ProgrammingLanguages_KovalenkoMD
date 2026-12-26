"""Функции обработки двумерного массива."""
from random import uniform


def make_matrix(rows, cols, a=-10.0, b=10.0):
    return [[uniform(a, b) for _ in range(cols)] for _ in range(rows)]


def shift_right(matrix, k):
    """Циклический сдвиг элементов каждой строки вправо на k."""
    cols = len(matrix[0])
    return [[row[(j - k) % cols] for j in range(cols)] for row in matrix]


def shift_down(matrix, k):
    """Циклический сдвиг элементов каждого столбца вниз на k."""
    rows = len(matrix)
    return [list(matrix[(i - k) % rows]) for i in range(rows)]


def shift(matrix, k, mode):
    """mode: 'r' - вправо, 'd' - вниз."""
    if mode == "r":
        return shift_right(matrix, k)
    if mode == "d":
        return shift_down(matrix, k)
    raise ValueError("режим должен быть r или d")


def to_text(matrix):
    return "\n".join(" ".join(f"{v:7.2f}" for v in row) for row in matrix)
