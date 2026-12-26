import random, sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from compiler import CompileError, Compiler
from interpreter import Interpreter
from lexer import tokenize
from parser import parse
from vm import VM, VMError


def build(src, fold=True):
    program = parse(tokenize("программа Т { " + src + " } конец"))
    compiler = Compiler(fold)
    compiler.compile_program(program.body)
    return compiler, program.body


def run_vm(src, fold=True):
    out = []
    VM(build(src, fold)[0], out.append).run()
    return out


def random_program(rng):
    def expr(depth=0):
        if depth > 2 or rng.random() < 0.4:
            return rng.choice(["a", "b", str(rng.randint(1, 9)), "0.5", "2.25"])
        return f"({expr(depth+1)} {rng.choice('+-*')} {expr(depth+1)})"
    return (f"a : вещ = {rng.randint(0, 9)}; b : вещ = 1.5; i : целое = 0; "
            f"пока i < {rng.randint(1, 4)} {{ "
            f"если {expr()} < {expr()} && a >= 0 {{ a += {expr()}; }} "
            f"иначе {{ b -= {expr()}; }} i += 1; }} печать(a, b, i);")


class VMTests(unittest.TestCase):
    def test_reference_listing(self):
        ops = [i.op for i in build("x = 3; печать(x * x + 1);")[0].code]
        self.assertEqual(ops, ["LOAD_CONST", "STORE_VAR", "LOAD_VAR", "LOAD_VAR",
                               "MUL", "LOAD_CONST", "ADD", "PRINT", "HALT"])

    def test_operand_order(self):
        self.assertEqual(run_vm("a=10; b=4; печать(a-b); печать(a/b);"), ["6", "2.5"])

    def test_jumps(self):
        src = ("s=0; i=0; пока i<3 { j=0; пока j<3 { если j==1 {s+=10;} "
               "иначе {s+=1;} j+=1; } i+=1; } печать(s);")
        self.assertEqual(run_vm(src), ["36"])

    def test_short_circuit(self):
        self.assertEqual(run_vm("x=0; печать(x != 0 && 1/x > 0);"), ["ложь"])

    def test_mixed_arithmetic(self):
        self.assertEqual(run_vm("печать(1 + 2.5); печать(2 * 3); печать(4 / 2);"),
                         ["3.5", "6", "2.0"])

    def test_int_widened_to_real(self):
        self.assertEqual(run_vm("x : вещ = 2; печать(x);"), ["2.0"])

    def test_typed_constant_pool(self):
        consts = build("a = 1; b = 1.0;")[0].consts
        self.assertEqual([type(c) for c in consts], [int, float])

    def test_errors(self):
        for src, text in [("печать(1/0);", "деление на ноль"),
                          ("печать(y);", "до присваивания"),
                          ("x : целое = 2.5;", "нельзя записать")]:
            with self.assertRaisesRegex(VMError, text):
                run_vm(src)

    def test_constant_folding(self):
        folded, plain = build("x = 2 * 3 + 4;")[0], build("x = 2 * 3 + 4;", False)[0]
        self.assertEqual((len(folded.code), len(plain.code)), (3, 7))

    def test_50_random_programs(self):
        rng = random.Random(17)
        for _ in range(50):
            src = random_program(rng)
            tree = []
            Interpreter(tree.append).run(build(src)[1])
            self.assertEqual(run_vm(src), tree, src)


if __name__ == "__main__":
    unittest.main()
