"""Обработка одномерного массива без готовых функций поиска и сортировки."""


def max_abs_index(data):
    """Индекс максимального по модулю элемента (первого, если их несколько)."""
    best = 0
    for i in range(1, len(data)):
        if abs(data[i]) > abs(data[best]):
            best = i
    return best


def sum_after_first_positive(data):
    """Сумма после первого положительного; None, если положительных нет."""
    found = False
    total = 0.0
    for value in data:
        if found:
            total += value
        elif value > 0:
            found = True
    return total if found else None


def rearrange(data, a, b):
    """Сначала элементы с целой частью из [a, b], затем остальные."""
    inside, outside = [], []
    for value in data:
        if a <= int(value) <= b:
            inside.append(value)
        else:
            outside.append(value)
    return inside + outside


def to_text(data):
    return " ".join(f"{v:6.2f}" for v in data)
