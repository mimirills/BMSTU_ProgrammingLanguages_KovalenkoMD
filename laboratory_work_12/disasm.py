"""Дизассемблер: пул констант с типами и листинг инструкций."""
from compiler import type_of


def disasm(compiler) -> str:
    names = {i: n for n, i in compiler.names.items()}
    lines = ["Пул констант:"]
    lines += [f"{i:3d}  {type_of(v):<7}{v!r}" for i, v in enumerate(compiler.consts)]
    lines.append("Код:")
    for index, instr in enumerate(compiler.code):
        op, arg = instr.op, instr.arg
        note = ""
        if op == "LOAD_CONST":
            note = f"{type_of(compiler.consts[arg])} {compiler.consts[arg]!r}"
        elif op in ("LOAD_VAR", "STORE_VAR", "CHECK_INT"):
            note = names[arg]
        text = f"{index:3d}  {op:<22}{'' if arg is None else arg:<4}"
        lines.append(f"{text}; {note}" if note else text.rstrip())
    return "\n".join(lines)
