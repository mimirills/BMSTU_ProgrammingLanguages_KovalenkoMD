import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from lexer import Lexer, LexError, tokenize


def pairs(src):
    return [(t.type, t.value) for t in tokenize(src)][:-1]


class Positive(unittest.TestCase):
    def test_declaration(self):
        self.assertEqual([t for t, _ in pairs("счёт : целое = 0;")],
                         ["ID", "SEP", "KW", "OP", "INT", "SEP"])

    def test_numbers(self):
        self.assertEqual([t for t, _ in pairs("0 0x1F 0b10 3.14 1e-5")],
                         ["INT", "INT", "INT", "FLOAT", "FLOAT"])

    def test_number_at_end(self):
        self.assertEqual(pairs("x = 5")[-1], ("INT", "5"))

    def test_operators(self):
        self.assertEqual([v for _, v in pairs("<= >= == != && || += ++")],
                         "<= >= == != && || += ++".split())

    def test_arrow_and_range(self):
        self.assertEqual(pairs("1..=5"), [("INT", "1"), ("OP", "..="), ("INT", "5")])

    def test_three_operators(self):
        self.assertEqual([v for _, v in pairs("=> = >")], ["=>", "=", ">"])

    def test_string_with_apostrophe(self):
        self.assertEqual(pairs('"a\'b"'), [("STR", "a'b")])

    def test_comments(self):
        self.assertEqual(pairs("// a\n# b\n/* c */ x"), [("ID", "x")])

    def test_coordinates(self):
        token = tokenize("x\n  y")[1]
        self.assertEqual((token.line, token.col), (2, 3))

    def test_digits_then_letters(self):
        self.assertEqual(pairs("123abc"), [("INT", "123"), ("ID", "abc")])


class Negative(unittest.TestCase):
    def fails(self, src, text):
        with self.assertRaisesRegex(LexError, text):
            tokenize(src)

    def test_separated_range(self):
        self.assertEqual([v for _, v in pairs("1.. =5")], ["1", "..", "=", "5"])

    def test_single_quote(self):
        self.fails("'a'", "недопустимый символ")

    def test_hex_without_digits(self):
        self.fails("0x", "ожидаются цифры")

    def test_bad_symbol(self):
        self.fails("x = @;", "недопустимый символ")

    def test_unclosed_comment(self):
        self.fails("/* abc", "незакрытый")

    def test_recovery(self):
        lexer = Lexer("@ x $")
        lexer.tokenize()
        self.assertEqual(len(lexer.errors), 2)


if __name__ == "__main__":
    unittest.main()
