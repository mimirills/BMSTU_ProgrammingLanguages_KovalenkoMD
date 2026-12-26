"""Общие функции построения графиков средствами turtle."""
import turtle as tr
from math import ceil, floor, log10

SCREEN_PART = 0.8      # доля экрана, занимаемая окном


def nice_step(length, parts=10):
    """Удобный шаг градации: 1, 2 или 5, умноженные на степень десяти."""
    raw = length / parts
    power = 10 ** floor(log10(raw))
    for factor in (1, 2, 5, 10):
        if raw <= factor * power:
            return factor * power


def setup(x_min, x_max, y_min, y_max, title):
    """Окно и мировая система координат с полями для подписей."""
    tr.setup(SCREEN_PART, SCREEN_PART)
    tr.title(title)
    pad_x = (x_max - x_min) * 0.08
    pad_y = (y_max - y_min) * 0.12
    tr.setworldcoordinates(x_min - pad_x, y_min - pad_y,
                           x_max + pad_x, y_max + pad_y)
    tr.tracer(0, 0)
    tr.hideturtle()


def line(x1, y1, x2, y2, color="black", width=1):
    tr.penup()
    tr.goto(x1, y1)
    tr.pendown()
    tr.pencolor(color)
    tr.pensize(width)
    tr.goto(x2, y2)
    tr.penup()


def text(x, y, value, size=10, align="center"):
    tr.penup()
    tr.goto(x, y)
    tr.pencolor("black")
    tr.write(value, align=align, font=("Arial", size, "normal"))


def axes(x_min, x_max, y_min, y_max, title):
    """Оси с градацией, названиями и заголовком."""
    x0 = min(max(0, x_min), x_max)
    y0 = min(max(0, y_min), y_max)
    dx, dy = x_max - x_min, y_max - y_min
    line(x_min, y0, x_max + dx * 0.03, y0)
    line(x0, y_min, x0, y_max + dy * 0.04)
    step = nice_step(dx)
    for i in range(ceil(x_min / step), floor(x_max / step) + 1):
        x = i * step
        line(x, y0 - dy * 0.008, x, y0 + dy * 0.008)
        if i != 0:
            text(x, y0 - dy * 0.045, f"{x:g}")
    step = nice_step(dy, 8)
    for i in range(ceil(y_min / step), floor(y_max / step) + 1):
        y = i * step
        line(x0 - dx * 0.005, y, x0 + dx * 0.005, y)
        text(x0 - dx * 0.012, y - dy * 0.012, f"{y:g}", align="right")
    text(x_max + dx * 0.05, y0, "X", 14)
    text(x0 + dx * 0.02, y_max + dy * 0.03, "Y", 14)
    text((x_min + x_max) / 2, y_max + dy * 0.08, title, 15)


def curve(points, color="blue"):
    """Ломаная по точкам; None в списке означает разрыв."""
    tr.pencolor(color)
    tr.pensize(3)
    tr.penup()
    for point in points:
        if point is None:
            tr.penup()
            continue
        tr.goto(point)
        tr.pendown()
    tr.penup()
