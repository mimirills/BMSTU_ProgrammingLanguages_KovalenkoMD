"""Синтаксический анализатор языка «Бауманец»: рекурсивный спуск."""
from ast_nodes import (Assign, BinOp, Block, Bool, Declare, If, Number, Print, Program, Return, String,
                       UnaryOp, Variable, While)
from tokens import Token

TYPES = {"целое", "цел", "вещ", "вещественное", "строка"}
# Уровни приоритета от слабого к сильному.
LEVELS = [{"||"}, {"&&"}, {"==", "!=", "<", ">", "<=", ">="},
          {"+", "-"}, {"*", "/", "%"}]


class ParseError(Exception):
    def __init__(self, msg, token):
        super().__init__(msg)
        self.msg, self.token = msg, token
        self.line, self.col = token.line, token.col

    def __str__(self):
        return f"ParseError [{self.line}:{self.col}]: {self.msg}"


class Parser:
    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    def peek(self, offset: int = 0) -> Token:
        return self.tokens[min(self.pos + offset, len(self.tokens) - 1)]

    def advance(self) -> Token:
        token = self.peek()
        self.pos += 1
        return token

    def check(self, *values) -> bool:
        token = self.peek()
        return token.type in ("KW", "OP", "SEP") and token.value in values

    def match(self, *values):
        return self.advance() if self.check(*values) else None

    def expect(self, value: str) -> Token:
        if not self.check(value):
            self.fail(f"ожидалось {value!r}")
        return self.advance()

    def expect_name(self) -> str:
        if self.peek().type != "ID":
            self.fail("ожидался идентификатор")
        return self.advance().value

    def fail(self, message):
        token = self.peek()
        found = token.value if token.type != "EOF" else "конец файла"
        raise ParseError(f"{message}, получено {found!r}", token)

    # ---------- программа и операторы ----------
    def parse_program(self) -> Program:
        self.expect("программа")
        name = self.expect_name()
        self.expect("{")
        body = []
        while not self.check("}") and self.peek().type != "EOF":
            body.append(self.parse_statement())
        self.expect("}")
        if self.peek().value != "конец":
            self.fail("ожидалось 'конец'")
        self.advance()
        if self.peek().type != "EOF":
            self.fail("после 'конец' не должно быть кода")
        return Program(name, body)

    def parse_block_body(self) -> list:
        self.expect("{")
        body = []
        while not self.check("}") and self.peek().type != "EOF":
            body.append(self.parse_statement())
        self.expect("}")
        return body

    def parse_statement(self):
        if self.check("если"):
            return self.parse_if()
        if self.match("пока"):
            condition = self.parse_expr()
            return While(condition, self.parse_block_body())
        if self.check("{"):
            return Block(self.parse_block_body())
        if self.match("возврат"):
            expr = None if self.check(";") else self.parse_expr()
            self.expect(";")
            return Return(expr)
        if self.check("печать") or (self.peek().value == "print"
                                    and self.peek(1).value == "("):
            return self.parse_print()
        if self.peek().type != "ID":
            self.fail("неожиданный токен в начале оператора")
        return self.parse_declare_or_assign()

    def parse_declare_or_assign(self):
        name = self.expect_name()
        if self.match(":"):
            if not self.check(*TYPES):
                self.fail("ожидался тип")
            type_name = self.advance().value
            expr = self.parse_expr() if self.match("=") else None
            self.expect(";")
            return Declare(name, type_name, expr)
        if not self.check("=", "+=", "-="):
            self.fail("ожидался оператор присваивания")
        op = self.advance().value
        expr = self.parse_expr()
        self.expect(";")
        return Assign(name, expr, op)

    def parse_print(self):
        self.advance()
        args = []
        if self.match("("):
            args.append(self.parse_expr())
            while self.match(","):
                args.append(self.parse_expr())
            self.expect(")")
        self.expect(";")
        return Print(args)

    def parse_if(self):
        self.expect("если")
        condition = self.parse_expr()
        then_body = self.parse_block_body()
        else_body = []
        if self.match("иначе"):
            else_body = ([self.parse_if()] if self.check("если")
                         else self.parse_block_body())
        return If(condition, then_body, else_body)

    # ---------- выражения ----------
    def parse_expr(self, level: int = 0):
        if level == len(LEVELS):
            return self.parse_unary()
        node = self.parse_expr(level + 1)
        while self.peek().type == "OP" and self.peek().value in LEVELS[level]:
            op = self.advance().value
            node = BinOp(op, node, self.parse_expr(level + 1))
        return node

    def parse_unary(self):
        if self.check("-", "!", "не"):
            op = self.advance().value
            return UnaryOp("-" if op == "-" else "!", self.parse_unary())
        if self.match("+"):
            return self.parse_unary()
        return self.parse_primary()

    def parse_primary(self):
        token = self.peek()
        if token.type == "INT":
            self.advance()
            base = {"0x": 16, "0b": 2}.get(token.value[:2].lower(), 10)
            return Number(int(token.value, base))
        if token.type == "FLOAT":
            self.advance()
            return Number(float(token.value))
        if token.type in ("STR",):
            self.advance()
            return String(token.value)
        if self.check("истина", "ложь"):
            return Bool(self.advance().value == "истина")
        if token.type == "ID":
            self.advance()
            return Variable(token.value)
        if self.match("("):
            node = self.parse_expr()
            self.expect(")")
            return node
        self.fail("неожиданный токен в выражении")


def parse(tokens: list[Token]) -> Program:
    return Parser(tokens).parse_program()
