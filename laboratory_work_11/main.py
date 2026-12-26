"""Разбор и печать дерева: python3 main.py [файл]"""
import sys
from dataclasses import fields, is_dataclass
from pathlib import Path

from lexer import LexError, tokenize
from parser import ParseError, parse


def dump(node, indent: int = 0, label: str = ""):
    """Печатает узел и всех его потомков с отступами."""
    pad = "  " * indent + (f"{label}: " if label else "")
    scalars, children = [], []
    for item in fields(node):
        value = getattr(node, item.name)
        if is_dataclass(value):
            children.append((item.name, value))
        elif isinstance(value, list) and value and is_dataclass(value[0]):
            children.extend((item.name, child) for child in value)
        elif value is not None and value != []:
            scalars.append(repr(value))
    tail = f"[{', '.join(scalars)}]" if scalars else ""
    print(f"{pad}{type(node).__name__}{tail}")
    for name, child in children:
        dump(child, indent + 1, name)


def main(path: str) -> int:
    try:
        tree = parse(tokenize(Path(path).read_text(encoding="utf-8")))
    except OSError as error:
        print(f"не удалось открыть файл: {error}")
        return 2
    except (LexError, ParseError) as error:
        print(error)
        return 1
    print("разбор завершён без ошибок")
    dump(tree)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "example.bmstu"))
