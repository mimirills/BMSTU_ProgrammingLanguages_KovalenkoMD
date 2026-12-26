"""Лабораторная работа № 8. Секторная диаграмма (Tkinter). Вариант 12."""
import tkinter as tk
from math import cos, radians, sin
from pathlib import Path
from tkinter import messagebox

SECTORS = 6                      # количество секторов
DATA_FILE = Path(__file__).parent / "lab_work_08_data.txt"
TITLE = "Лидеры мирового рынка ПК, 1996 г. (доля, %)"
COLORS = ("#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#bab0ac",
          "#edc948", "#b07aa1")


def load_data(path, count):
    """Читает строки 'наименование;процент'."""
    names, percents = [], []
    with open(path, encoding="utf-8") as source:
        for line in source:
            if line.strip():
                name, value = line.strip().split(";")
                names.append(name)
                percents.append(float(value.replace(",", ".")))
    if len(names) != count:
        raise ValueError(f"в файле должно быть {count} строк")
    if any(p < 0 for p in percents) or sum(percents) <= 0:
        raise ValueError("проценты должны быть неотрицательными")
    return names, percents


def draw_pie(canvas, x, y, radius, count, percents, names):
    """Секторная диаграмма с подписью каждого сектора."""
    total = sum(percents)
    start = 90.0
    box = (x - radius, y - radius, x + radius, y + radius)
    for i in range(count):
        extent = 360 * percents[i] / total
        color = COLORS[i % len(COLORS)]
        canvas.create_arc(box, start=start, extent=-min(extent, 359.999),
                          fill=color, outline="white", width=2)
        middle = radians(start - extent / 2)
        edge_x = x + radius * cos(middle)
        edge_y = y - radius * sin(middle)
        label_x = x + 1.15 * radius * cos(middle)
        label_y = y - 1.15 * radius * sin(middle)
        canvas.create_line(edge_x, edge_y, label_x, label_y, fill="gray")
        canvas.create_text(label_x, label_y, text=f"{names[i]}: {percents[i]:g}%",
                           anchor="w" if cos(middle) >= 0 else "e",
                           font=("Arial", 12))
        start -= extent


def main():
    root = tk.Tk()
    root.title("Секторная диаграмма")
    try:
        names, percents = load_data(DATA_FILE, SECTORS)
    except (OSError, ValueError) as error:
        messagebox.showerror("Ошибка исходных данных", str(error))
        root.destroy()
        return
    width = int(root.winfo_screenwidth() * 0.7)
    height = int(root.winfo_screenheight() * 0.7)
    canvas = tk.Canvas(root, width=width, height=height, bg="white")
    canvas.pack(fill="both", expand=True)

    def redraw(event):
        """Перерисовка при изменении размеров окна."""
        canvas.delete("all")
        canvas.create_text(event.width / 2, 30, text=TITLE,
                           font=("Arial", 16, "bold"))
        radius = min(event.width / 2 - 200, event.height / 2 - 80)
        draw_pie(canvas, event.width / 2, event.height / 2 + 20,
                 max(radius, 50), SECTORS, percents, names)

    canvas.bind("<Configure>", redraw)
    root.mainloop()


if __name__ == "__main__":
    main()
