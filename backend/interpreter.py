from lexer import Lexer, Token
from parser import Parser, Number ,BinOp

def evaluate(node):
    if isinstance(node, Number):
        return node.value
    if isinstance(node, BinOp):
        left_value = evaluate(node.left)
        right_value = evaluate(node.right)

        if node.op == "+":
            return left_value + right_value
        if node.op == "-":
            return left_value - right_value
        if node.op == "*":
            return left_value * right_value
        if node.op == "/":
            if node.op == 0:
                return ZeroDivisionError("division by zero")
            return left_value / right_value

        if node.op == "?":
            return right_value % left_value == 0
        raise Exception(f"Unknow Operator:{node.op}")

    raise Exception(f"Unknow Node:{node}")


def run(source: str):
    tokens = Lexer(source).tokenize()
    ast = Parser(tokens).parse()
    return evaluate(ast)


if __name__ == "__main__":
    test_inputs = [
        "3 + 4 * 2",
        "(3 + 4) * 2",
        "6 ? 12",
        "24 ? 12",
        "10 - 4 / 2",
    ]

    for src in test_inputs:
        result = run(src)
        print(f"{src!r}  ->  {result}")