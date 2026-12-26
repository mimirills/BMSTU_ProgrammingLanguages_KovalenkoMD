"""Компилятор AST в стековый байткод. Вариант 12: вещественные числа, пул констант с типами, смешанная арифметика."""
import operator

from ast_nodes import (Assign, BinOp, Block, Bool, Declare, If, Number, Print, Return, String, UnaryOp,
                       Variable, While)
from instruction import Instruction

BINARY = {"+": "ADD", "-": "SUB", "*": "MUL", "/": "DIV", "%": "MOD",
          "==": "EQ", "!=": "NE", "<": "LT", ">": "GT", "<=": "LE", ">=": "GE"}
FOLD = {"+": operator.add, "-": operator.sub, "*": operator.mul}
DEFAULTS = {"целое": 0, "цел": 0, "вещ": 0.0, "вещественное": 0.0, "строка": ""}


class CompileError(Exception):
    pass


INTEGER = {"целое", "цел"}
REAL = {"вещ", "вещественное"}


def type_of(value) -> str:
    return {bool: "лог", int: "цел", float: "вещ", str: "строка"}[type(value)]


def convert(declared, name, value):
    """Приведение при присваивании: цел расширяется до вещ, обратно нельзя."""
    if declared in REAL and type(value) is int:
        return float(value)
    if declared in INTEGER and type(value) is float:
        raise TypeError(f"вещественное значение нельзя записать в целую {name!r}")
    return value


class Compiler:
    def __init__(self, fold: bool = True):
        self.fold = fold                      # свёртка констант
        self.code: list[Instruction] = []
        self.consts: list = []
        self.names: dict[str, int] = {}       # глобальные переменные
        self.types: dict[str, str] = {}       # объявленные типы

    def emit(self, op: str, arg: int | None = None) -> int:
        self.code.append(Instruction(op, arg))
        return len(self.code) - 1

    def patch(self, position: int):
        self.code[position].arg = len(self.code)

    def const(self, value):
        for i, item in enumerate(self.consts):
            if type(item) is type(value) and item == value:
                break
        else:
            i = len(self.consts)
            self.consts.append(value)
        self.emit("LOAD_CONST", i)

    def load(self, name: str):
        self.emit("LOAD_VAR", self.names.setdefault(name, len(self.names)))

    def store(self, name: str):
        declared = self.types.get(name)
        if declared in REAL:
            self.emit("TO_FLOAT")
        elif declared in INTEGER:
            self.emit("CHECK_INT", self.names.setdefault(name, len(self.names)))
        self.emit("STORE_VAR", self.names.setdefault(name, len(self.names)))

    def compile_program(self, body: list):
        for node in body:
            self.compile_stmt(node)
        self.emit("HALT")

    def constant_value(self, node):
        """(True, значение), если поддерево состоит только из чисел."""
        if isinstance(node, Number):
            return True, node.value
        if isinstance(node, BinOp) and node.op in FOLD:
            ok_left, left = self.constant_value(node.left)
            ok_right, right = self.constant_value(node.right)
            if ok_left and ok_right:
                return True, FOLD[node.op](left, right)
        return False, None

    def compile_expr(self, node):
        if self.fold and isinstance(node, BinOp):
            ok, value = self.constant_value(node)
            if ok:
                self.const(value)
                return
        match node:
            case Number(value) | Bool(value) | String(value):
                self.const(value)
            case Variable(name):
                self.load(name)
            case UnaryOp(op, operand):
                self.compile_expr(operand)
                self.emit("UMINUS" if op == "-" else "NOT")
            case BinOp("&&" | "||" as op, left, right):
                self.compile_expr(left)
                jump = self.emit("JUMP_IF_FALSE_OR_POP" if op == "&&"
                                 else "JUMP_IF_TRUE_OR_POP")
                self.compile_expr(right)
                self.patch(jump)
            case BinOp(op, left, right):
                self.compile_expr(left)
                self.compile_expr(right)
                self.emit(BINARY[op])
            case _:
                raise CompileError(f"неизвестный узел: {node!r}")

    def compile_body(self, body: list):
        for stmt in body:
            self.compile_stmt(stmt)

    def compile_stmt(self, node):
        match node:
            case Declare(name, type_name, expr):
                if expr is None:
                    self.const(DEFAULTS[type_name])
                else:
                    self.compile_expr(expr)
                self.types[name] = type_name
                self.store(name)
            case Assign(name, expr, op):
                if op == "=":
                    self.compile_expr(expr)
                else:
                    self.load(name)
                    self.compile_expr(expr)
                    self.emit("ADD" if op == "+=" else "SUB")
                self.store(name)
            case Print(args):
                for arg in args:
                    self.compile_expr(arg)
                self.emit("PRINT", None if len(args) == 1 else len(args))
            case Block(body):
                self.compile_body(body)
            case If(condition, then_body, else_body):
                self.compile_expr(condition)
                to_else = self.emit("JUMP_IF_FALSE")
                self.compile_body(then_body)
                to_end = self.emit("JUMP_FWD")
                self.patch(to_else)
                self.compile_body(else_body)
                self.patch(to_end)
            case While(condition, body):
                start = len(self.code)
                self.compile_expr(condition)
                to_end = self.emit("JUMP_IF_FALSE")
                self.compile_body(body)
                self.emit("LOOP", start)
                self.patch(to_end)
            case Return(expr):
                if expr is not None:
                    self.compile_expr(expr)
                    self.emit("POP")
                self.emit("HALT")
            case _:
                raise CompileError(f"неизвестный оператор: {node!r}")
