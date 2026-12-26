"""Замеры: CPython, интерпретатор дерева, собственная ВМ (среднее из 5)."""
import timeit

from compiler import Compiler
from interpreter import Interpreter
from lexer import tokenize
from parser import parse
from vm import VM

N = 200_000
SOURCE = f"""программа Замер {{
    s = 0;
    i = 0;
    пока i < {N} {{
        s += i % 7;
        i += 1;
    }}
    печать(s);
}} конец"""

PYTHON = f"""
def main():
    s = 0
    i = 0
    while i < {N}:
        s += i % 7
        i += 1
    out(s)
main()
"""


def main():
    body = parse(tokenize(SOURCE)).body
    compiler = Compiler()
    compiler.compile_program(body)
    native = compile(PYTHON, "<bench>", "exec")
    silent = lambda *_: None
    runners = {"CPython": lambda: exec(native, {"out": silent}),
               "Интерпретатор дерева": lambda: Interpreter(silent).run(body),
               "Виртуальная машина": lambda: VM(compiler, silent).run()}
    base = None
    print(f"Размер теста: цикл из {N} итераций")
    for name, action in runners.items():
        seconds = sum(timeit.repeat(action, number=1, repeat=5)) / 5
        base = base or seconds
        print(f"{name:<22} {seconds:8.4f} с   x{seconds / base:.1f}")


if __name__ == "__main__":
    main()
