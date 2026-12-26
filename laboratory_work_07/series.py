"""Ряд варианта 12: 1/(x+3) = sum (-1)^n (x+1)^n / 2^(n+1), -3 < x < 1."""


def series(x, eps):
    """Возвращает (сумма, число членов); |очередной член| < eps не берётся дальше."""
    term = 0.5          # a0
    total = term
    count = 1
    while abs(term) >= eps:
        term *= -(x + 1) / 2      # рекуррентное соотношение
        total += term
        count += 1
    return total, count
