"""Самопроверка парсера без сторонних библиотек: python3 tests/check.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ast_nodes import Assign, Declare, If, Print, Program, Return, While
from lexer import LexError, tokenize
from parser import ParseError, parse


def program(body):
    return "программа Т { " + body + " } конец"


def body(text):
    return parse(tokenize(program(text))).body


def expr(text):
    return body("s = " + text + ";")[0].expr


def error(source, kind, text, line=None, col=None):
    try:
        parse(tokenize(source))
    except kind as e:
        return (text in e.msg and line in (None, e.line)
                and col in (None, e.col))
    return False


def program_root():
    tree = parse(tokenize(program("x : целое = 2 + 3;")))
    return isinstance(tree, Program) and tree.name == "Т"


def declarations():
    a, b = body('x : целое; y : строка = "текст";')
    return (isinstance(a, Declare) and a.expr is None
            and b.expr.value == "текст")


def literals():
    nodes = body("a = 3.14; b = 0x1F; c = 0b1010; d = 1e-5;")
    return [n.expr.value for n in nodes] == [3.14, 31, 10, 1e-5]


def priority():
    e = expr("2 + x * 3")
    return e.op == "+" and e.left.value == 2 and e.right.op == "*"


def associativity():
    e = expr("1 - 2 - 3")
    return e.op == "-" and e.left.op == "-" and e.right.value == 3


def parentheses():
    e = expr("(2 + 3) * 4")
    return e.op == "*" and e.left.op == "+"


def unary():
    e = expr("-x + !y")
    return (e.left.op, e.right.op) == ("-", "!")


def logic_levels():
    node = body("если x != 3 && y > 0 || 1 == 2 { печать; }")[0]
    return node.condition.op == "||" and node.condition.left.op == "&&"


def if_else():
    node = body('если x < 10 { печать(x); } иначе { печать("много"); }')[0]
    return (isinstance(node, If) and len(node.then_body) == 1
            and len(node.else_body) == 1)


def loop():
    node = body("пока i < 5 { i += 1; }")[0]
    return isinstance(node, While) and len(node.body) == 1


def print_forms():
    a, b = body("печать; печать(x);")
    return isinstance(a, Print) and a.args == [] and b.args[0].name == "x"


def return_expr():
    node = body("возврат x * 2;")[0]
    return isinstance(node, Return) and node.expr.op == "*"


def compound():
    a, b = body("s += 1; s -= 2;")
    return isinstance(a, Assign) and (a.op, b.op) == ("+=", "-=")


def escape():
    return body('печать("привет\\n");')[0].args[0].value == "привет\n"


def unknown_symbol():
    return error("программа Т {\n $\n} конец", LexError, "недопустимый", 2, 2)


def unclosed_string():
    return error('программа Т { s = "абв; } конец', LexError, "не закрыт")


def bad_escape():
    source = 'программа Т { s = "а\\qб"; } конец'
    return error(source, LexError, "escape", 1, source.index("\\") + 1)


def missing_semicolon():
    source = "программа Т {\n x : целое = 2\n} конец"
    return error(source, ParseError, "';'", 3, 1)


CHECKS = [program_root, declarations, literals, priority, associativity,
          parentheses, unary, logic_levels, if_else, loop, print_forms,
          return_expr, compound, escape, unknown_symbol, unclosed_string,
          bad_escape, missing_semicolon]


def main():
    passed = 0
    for number, check in enumerate(CHECKS, 1):
        try:
            ok = check()
        except Exception:
            ok = False
        passed += ok
        print(f"[{number:02d}] {'PASS' if ok else 'FAIL'} {check.__name__}")
    failed = len(CHECKS) - passed
    print(f"итог: {passed}/{len(CHECKS)}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
