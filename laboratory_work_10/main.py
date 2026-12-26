"""Таблица токенов: python3 main.py [файл]"""
import sys
from pathlib import Path

from lexer import Lexer


def main(path: str) -> int:
    try:
        source = Path(path).read_text(encoding="utf-8")
    except OSError as error:
        print(f"Ошибка чтения файла: {error}", file=sys.stderr)
        return 2
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    print(f"{'№':>4}  {'Тип':<6}  {'Значение':<20}  {'Строка':>6}  {'Столбец':>7}")
    print("-" * 51)
    for number, t in enumerate(tokens, 1):
        value = t.value.replace("\n", "\\n").replace("\t", "\\t")
        print(f"{number:>4}  {t.type:<6}  {value:<20}  {t.line:>6}  {t.col:>7}")
    for error in lexer.errors:
        print(error)
    return 1 if lexer.errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "programm.bmstu"))
