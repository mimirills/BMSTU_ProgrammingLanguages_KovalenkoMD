"""Интерпретатор дерева (эталон семантики для проверки и замеров)."""
from ast_nodes import (Assign, BinOp, Block, Bool, Declare, If, Number, Print, Return, String, UnaryOp,
                       Variable, While)
from compiler import DEFAULTS, convert
from vm import BINARY, show
from compiler import BINARY as NAMES


class _Return(Exception):
    pass


class Interpreter:
    def __init__(self, out=print):
        self.out = out
        self.env: dict = {}
        self.types: dict = {}

    def run(self, body: list):
        try:
            for node in body:
                self.execute(node)
        except _Return:
            pass

    def evaluate(self, node):
        match node:
            case Number(value) | Bool(value) | String(value):
                return value
            case Variable(name):
                return self.env[name]
            case UnaryOp(op, operand):
                value = self.evaluate(operand)
                return -value if op == "-" else not value
            case BinOp(op, left, right):
                first = self.evaluate(left)
                if op == "&&":
                    return first and self.evaluate(right)
                if op == "||":
                    return first or self.evaluate(right)
                return BINARY[NAMES[op]](first, self.evaluate(right))

    def store(self, name, value):
        self.env[name] = convert(self.types.get(name), name, value)

    def execute(self, node):
        match node:
            case Declare(name, type_name, expr):
                self.types[name] = type_name
                self.store(name, DEFAULTS[type_name] if expr is None
                           else self.evaluate(expr))
            case Assign(name, expr, op):
                value = self.evaluate(expr)
                if op == "+=":
                    value = self.env[name] + value
                elif op == "-=":
                    value = self.env[name] - value
                self.store(name, value)
            case Print(args):
                self.out(" ".join(show(self.evaluate(a)) for a in args))
            case Block(body):
                for stmt in body:
                    self.execute(stmt)
            case If(condition, then_body, else_body):
                for stmt in then_body if self.evaluate(condition) else else_body:
                    self.execute(stmt)
            case While(condition, body):
                while self.evaluate(condition):
                    for stmt in body:
                        self.execute(stmt)
            case Return(expr):
                raise _Return
