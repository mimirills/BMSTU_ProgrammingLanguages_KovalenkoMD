"""Компиляция и запуск.

python3 main.py файл.bmstu   - листинг байткода и выполнение
python3 main.py              - интерактивный режим (REPL)
"""
import sys
from pathlib import Path

from compiler import CompileError, Compiler
from disasm import disasm
from lexer import LexError, tokenize
from parser import ParseError, Parser, parse
from vm import VM, VMError, UNSET

ERRORS = (LexError, ParseError, CompileError, VMError, RecursionError)


def compile_source(source: str) -> Compiler:
    compiler = Compiler()
    compiler.compile_program(parse(tokenize(source)).body)
    return compiler


def execute(source: str, listing: bool = True, out=print):
    compiler = compile_source(source)
    if listing:
        out("=== БАЙТКОД ===")
        out(disasm(compiler))
        out("=== ВЫПОЛНЕНИЕ ===")
    VM(compiler, out).run()


def repl():
    """Значения и типы переменных сохраняются между строками."""
    types, values = {}, {}
    print("Бауманец. Пустая строка - выход.")
    while line := input(">>> ").strip():
        try:
            parser = Parser(tokenize(line))
            body = []
            while parser.peek().type != "EOF":
                body.append(parser.parse_statement())
            compiler = Compiler()
            for name in values:
                compiler.names[name] = len(compiler.names)
            compiler.types = dict(types)
            compiler.compile_program(body)
            vm = VM(compiler)
            for name, value in values.items():
                vm.globals[compiler.names[name]] = value
            vm.run()
            types = compiler.types
            values = {n: vm.globals[i] for n, i in compiler.names.items()
                      if vm.globals[i] is not UNSET}
        except ERRORS as error:
            print(error)


def main(argv: list) -> int:
    if not argv:
        repl()
        return 0
    try:
        execute(Path(argv[0]).read_text(encoding="utf-8"))
    except OSError as error:
        print(f"не удалось открыть файл: {error}")
        return 2
    except ERRORS as error:
        print(error)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
