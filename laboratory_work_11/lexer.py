"""Лексический анализатор языка «Бауманец» (вариант 12: операторы => и ..=)."""
from tokens import Token

KEYWORDS = {"если", "иначе", "пока", "возврат", "функция", "истина", "ложь",
            "программа", "конец", "печать", "не",
            "целое", "цел", "вещ", "вещественное", "строка"}
SEPARATORS = set("(){}[],;.:")
SINGLE_OPS = set("+-*/%=<>!")
TRIPLE_OPS = {"..="}
DOUBLE_OPS = {"==", "!=", "<=", ">=", "+=", "-=", "&&", "||", "++", "=>", ".."}
ESCAPES = {"n": "\n", "t": "\t", '"': '"', "'": "'", "\\": "\\"}
DEC, HEX, BIN = "0123456789", "0123456789abcdefABCDEF", "01"


class LexError(Exception):
    def __init__(self, msg, line, col):
        super().__init__(msg)
        self.msg, self.line, self.col = msg, line, col

    def __str__(self):
        return f"LexError [{self.line}:{self.col}]: {self.msg}"


class Lexer:
    def __init__(self, source: str):
        self.src = source
        self.pos, self.line, self.col = 0, 1, 1
        self.errors: list[LexError] = []

    def peek(self, offset: int = 0) -> str:
        i = self.pos + offset
        return self.src[i] if i < len(self.src) else ""

    def next_is(self, chars: str, offset: int = 0) -> bool:
        """Проверка символа из набора; конец файла не подходит никогда."""
        ch = self.peek(offset)
        return ch != "" and ch in chars

    def advance(self) -> str:
        ch = self.src[self.pos]
        self.pos += 1
        if ch == "\n":
            self.line, self.col = self.line + 1, 1
        else:
            self.col += 1
        return ch

    def tokenize(self) -> list[Token]:
        """Разбирает весь файл; ошибки накапливаются в self.errors."""
        tokens = []
        while self.pos < len(self.src):
            try:
                token = self.next_token()
            except LexError as error:
                self.errors.append(error)
                continue
            if token is not None:
                tokens.append(token)
        tokens.append(Token("EOF", "", self.line, self.col))
        return tokens

    def next_token(self):
        ch = self.peek()
        if ch.isspace() or ch == "\ufeff":
            self.advance()
        elif ch == "#" or (ch == "/" and self.peek(1) == "/"):
            while self.peek() not in ("", "\n"):
                self.advance()
        elif ch == "/" and self.peek(1) == "*":
            self.skip_block_comment()
        elif ch in DEC:
            return self.read_number()
        elif ch.isalpha() or ch == "_":
            return self.read_identifier()
        elif ch == '"':
            return self.read_string()
        else:
            return self.read_operator()
        return None

    def skip_block_comment(self):
        line, col = self.line, self.col
        self.advance()
        self.advance()
        while self.peek():
            if self.peek() == "*" and self.peek(1) == "/":
                self.advance()
                self.advance()
                return
            self.advance()
        raise LexError("незакрытый блочный комментарий", line, col)

    def read_operator(self) -> Token:
        line, col = self.line, self.col
        # Максимальное совпадение: сначала три символа, затем два, затем один.
        # Просмотр через peek не сдвигает позицию, поэтому откат не нужен.
        for size, table in ((3, TRIPLE_OPS), (2, DOUBLE_OPS)):
            lexeme = self.src[self.pos:self.pos + size]
            if lexeme in table:
                for _ in range(size):
                    self.advance()
                return Token("OP", lexeme, line, col)
        ch = self.advance()
        if ch in SEPARATORS:
            return Token("SEP", ch, line, col)
        if ch in SINGLE_OPS:
            return Token("OP", ch, line, col)
        raise LexError(f"недопустимый символ {ch!r}", line, col)

    def digits(self, allowed: str):
        while self.next_is(allowed):
            self.advance()

    def read_number(self) -> Token:
        line, col, start = self.line, self.col, self.pos
        kind = "INT"
        if self.peek() == "0" and self.next_is("xXbB", 1):
            prefix = self.advance() + self.advance()
            allowed = HEX if prefix.lower() == "0x" else BIN
            if not self.next_is(allowed):
                raise LexError(f"ожидаются цифры после {prefix!r}", line, col)
            self.digits(allowed)
        else:
            self.digits(DEC)
            if self.peek() == "." and self.next_is(DEC, 1):
                kind = "FLOAT"
                self.advance()
                self.digits(DEC)
            if self.next_is("eE"):
                kind = "FLOAT"
                self.advance()
                if self.next_is("+-"):
                    self.advance()
                if not self.next_is(DEC):
                    raise LexError("ожидаются цифры в экспоненте",
                                   self.line, self.col)
                self.digits(DEC)
        return Token(kind, self.src[start:self.pos], line, col)

    def read_identifier(self) -> Token:
        line, col, start = self.line, self.col, self.pos
        while self.peek().isalnum() or self.peek() == "_":
            self.advance()
        lexeme = self.src[start:self.pos]
        return Token("KW" if lexeme in KEYWORDS else "ID", lexeme, line, col)

    def read_escape(self) -> str:
        line, col = self.line, self.col
        self.advance()  # обратный слэш
        ch = self.peek()
        if ch not in ESCAPES:
            raise LexError(f"неизвестная escape-последовательность \\{ch}",
                           line, col)
        self.advance()
        return ESCAPES[ch]

    def read_string(self) -> Token:
        line, col = self.line, self.col
        self.advance()
        parts = []
        while self.peek() not in ("", "\n"):
            if self.peek() == '"':
                self.advance()
                return Token("STR", "".join(parts), line, col)
            if self.peek() == "\\":
                parts.append(self.read_escape())
            else:
                parts.append(self.advance())
        raise LexError("строковый литерал не закрыт", line, col)


def tokenize(source: str) -> list[Token]:
    """Интерфейс для парсера: при ошибке бросает первую LexError."""
    lexer = Lexer(source)
    tokens = lexer.tokenize()
    if lexer.errors:
        raise lexer.errors[0]
    return tokens
