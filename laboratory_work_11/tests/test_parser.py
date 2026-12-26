import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ast_nodes import *
from lexer import LexError, tokenize
from parser import ParseError, parse


def body(src):
    return parse(tokenize("программа Т { " + src + " } конец")).body


class ParserTests(unittest.TestCase):
    def test_program(self):
        self.assertEqual(parse(tokenize("программа Т { } конец")).name, "Т")

    def test_declarations(self):
        a, b = body('x : целое; y : строка = "a";')
        self.assertIsNone(a.expr)
        self.assertEqual(b.expr, String("a"))

    def test_literals(self):
        got = [n.expr.value for n in body("a=3.14; b=0x1F; c=0b1010; d=1e-5;")]
        self.assertEqual(got, [3.14, 31, 10, 1e-5])

    def test_priority(self):
        self.assertEqual(body("s = 2 + x * 3;")[0].expr,
                         BinOp("+", Number(2), BinOp("*", Variable("x"), Number(3))))

    def test_left_associativity(self):
        self.assertEqual(body("s = 1 - 2 - 3;")[0].expr.left.op, "-")

    def test_parentheses(self):
        self.assertEqual(body("s = (2 + 3) * 4;")[0].expr.op, "*")

    def test_unary(self):
        expr = body("s = -x + !y;")[0].expr
        self.assertEqual((expr.left.op, expr.right.op), ("-", "!"))

    def test_logic_levels(self):
        cond = body("если x != 3 && y > 0 || 1 == 2 { печать; }")[0].condition
        self.assertEqual(cond.op, "||")

    def test_if_else_while(self):
        node, loop = body("если x < 1 { печать(x); } иначе { печать; } "
                          "пока (x < 5) { x += 1; }")
        self.assertEqual((len(node.then_body), len(node.else_body)), (1, 1))
        self.assertIsInstance(loop, While)

    def test_print_and_return(self):
        first, second, third = body("печать; печать(1, 2); возврат x * 2;")
        self.assertEqual((first.args, len(second.args), third.expr.op), ([], 2, "*"))

    def test_missing_semicolon(self):
        with self.assertRaises(ParseError) as ctx:
            parse(tokenize("программа Т {\n x : целое = 2\n} конец"))
        self.assertEqual((ctx.exception.line, ctx.exception.col), (3, 1))

    def test_missing_end(self):
        with self.assertRaisesRegex(ParseError, "конец"):
            parse(tokenize("программа Т { }"))

    def test_escape_position(self):
        with self.assertRaises(LexError) as ctx:
            tokenize('s = "а\\qб";')
        self.assertEqual(ctx.exception.col, 7)


if __name__ == "__main__":
    unittest.main()
