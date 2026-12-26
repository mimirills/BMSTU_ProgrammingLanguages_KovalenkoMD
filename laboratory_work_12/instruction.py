from dataclasses import dataclass


@dataclass
class Instruction:
    op: str
    arg: int | None = None
