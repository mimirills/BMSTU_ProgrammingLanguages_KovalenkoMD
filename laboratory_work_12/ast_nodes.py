"""Узлы абстрактного синтаксического дерева."""
from dataclasses import dataclass, field


@dataclass
class Program:
    name: str
    body: list


@dataclass
class Declare:
    name: str
    type_name: str
    expr: object = None


@dataclass
class Assign:
    name: str
    expr: object
    op: str = "="


@dataclass
class Print:
    args: list


@dataclass
class If:
    condition: object
    then_body: list
    else_body: list = field(default_factory=list)


@dataclass
class While:
    condition: object
    body: list


@dataclass
class Return:
    expr: object = None


@dataclass
class Block:
    body: list


@dataclass
class BinOp:
    op: str
    left: object
    right: object


@dataclass
class UnaryOp:
    op: str
    operand: object


@dataclass
class Number:
    value: float


@dataclass
class String:
    value: str


@dataclass
class Bool:
    value: bool


@dataclass
class Variable:
    name: str
