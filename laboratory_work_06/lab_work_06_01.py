"""Лабораторная работа № 6. Программа работы № 1 с вводом-выводом в файлы."""
from pathlib import Path

from formulas import calc_z1, calc_z2, show

FOLDER = Path(__file__).parent


def main():
    try:
        with open(FOLDER / "lab_06_01_in.txt", encoding="utf-8") as source, \
             open(FOLDER / "lab_06_01_out.txt", "w", encoding="utf-8") as target:
            target.write(f"{'a':>8} {'z1':>15} {'z2':>15}\n")
            for line in source:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                try:
                    a = float(line)
                except ValueError:
                    target.write(f"ошибочная строка: {line}\n")
                    continue
                target.write(f"{a:8.3f} {show(calc_z1(a)):>15} "
                             f"{show(calc_z2(a)):>15}\n")
    except OSError as error:
        print("Ошибка работы с файлом:", error)
        return
    print("Результат записан в lab_06_01_out.txt")


if __name__ == "__main__":
    main()
