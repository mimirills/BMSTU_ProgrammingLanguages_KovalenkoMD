"""Стековая виртуальная машина (вариант 12: смешанная арифметика)."""
import operator

BINARY = {"ADD": operator.add, "SUB": operator.sub, "MUL": operator.mul,
          "DIV": operator.truediv, "MOD": operator.mod, "EQ": operator.eq,
          "NE": operator.ne, "LT": operator.lt, "GT": operator.gt,
          "LE": operator.le, "GE": operator.ge}
UNSET = object()


class VMError(RuntimeError):
    pass


def show(value) -> str:
    if isinstance(value, bool):
        return "истина" if value else "ложь"
    return str(value)


class VM:
    def __init__(self, compiler, out=print):
        self.compiler, self.out = compiler, out
        self.stack: list = []
        self.globals: list = [UNSET] * len(compiler.names)

    def pop(self):
        if not self.stack:
            raise VMError("стек вычислений пуст")
        return self.stack.pop()

    def read(self, table: list, index: int, names: dict):
        value = table[index]
        if value is UNSET:
            name = next(n for n, i in names.items() if i == index)
            raise VMError(f"переменная {name!r} используется до присваивания")
        return value

    def run(self):
        code, consts = self.compiler.code, self.compiler.consts
        stack = self.stack
        names = self.compiler.names
        variables = self.globals
        ip = 0
        while ip < len(code):
            instr = code[ip]
            ip += 1
            op, arg = instr.op, instr.arg
            if op == "LOAD_CONST":
                stack.append(consts[arg])
            elif op == "LOAD_VAR":
                value = variables[arg]
                if value is UNSET:
                    value = self.read(variables, arg, names)  # сообщение об ошибке
                stack.append(value)
            elif op == "STORE_VAR":
                variables[arg] = stack.pop() if stack else self.pop()
            elif op == "TO_FLOAT":
                value = self.pop()
                stack.append(float(value) if type(value) is int else value)
            elif op == "CHECK_INT":
                if type(stack[-1]) is float:
                    name = next(n for n, i in names.items() if i == arg)
                    raise VMError(f"вещественное значение нельзя записать в целую {name!r}")
            elif op in BINARY:
                if len(stack) < 2:
                    raise VMError("стек вычислений пуст")
                right, left = stack.pop(), stack.pop()
                try:
                    stack.append(BINARY[op](left, right))
                except ZeroDivisionError:
                    raise VMError("деление на ноль") from None
                except TypeError:
                    raise VMError(f"несовместимые типы в операции {op}") from None
            elif op == "UMINUS":
                stack.append(-self.pop())
            elif op == "NOT":
                stack.append(not self.pop())
            elif op == "JUMP_IF_FALSE":
                if not self.pop():
                    ip = arg
            elif op in ("JUMP_IF_FALSE_OR_POP", "JUMP_IF_TRUE_OR_POP"):
                if bool(stack[-1]) == (op == "JUMP_IF_TRUE_OR_POP"):
                    ip = arg
                else:
                    self.pop()
            elif op in ("JUMP_FWD", "LOOP"):
                ip = arg
            elif op == "PRINT":
                values = [self.pop() for _ in range(1 if arg is None else arg)][::-1]
                self.out(" ".join(show(v) for v in values))
            elif op == "POP":
                self.pop()
            elif op == "HALT":
                break
            else:
                raise VMError(f"неизвестная инструкция: {op}")
        if stack:
            raise VMError(f"стек не пуст после HALT: {stack}")


def run(compiler, out=print):
    VM(compiler, out).run()
