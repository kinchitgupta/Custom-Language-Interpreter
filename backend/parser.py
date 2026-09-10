
from dataclasses import dataclass
from lexer import Lexer, Token, NUMBER, PLUS, MINUS, STAR, SLASH, LPAREN, RPAREN, QUESTION, EOF



@dataclass
class Number:
    value: float

    def __repr__(self):
        return f"Number({self.value})"


@dataclass
class BinOp:
    left: object    # another Number or BinOp
    op: str         # e.g. "+", "*", "?"
    right: object   # another Number or BinOp

    def __repr__(self):
        return f"({self.left} {self.op} {self.right})"


class Parser:

    def __init__(self, tokens: list[Token]):
        self.tokens = tokens
        self.pos = 0

    def current_token(self):
        return self.tokens[self.pos]

    def eat(self, expected_type):

        token = self.current_token()
        if token.type != expected_type:
            raise SyntaxError(f"Expected {expected_type} but got {token.type}")
        self.pos += 1
        return token

    def parse(self):

        node = self.parse_question()
        if self.current_token().type != EOF:
            raise SyntaxError(f"Unexpected token after expression: {self.current_token()}")
        return node

    def parse_question(self):

        node = self.parse_expr()
        if self.current_token().type == QUESTION:
            self.eat(QUESTION)
            right = self.parse_expr()
            node = BinOp(node, "?", right)
        return node

    def parse_expr(self):

        node = self.parse_term()
        while self.current_token().type in (PLUS, MINUS):
            op_token = self.current_token()
            self.eat(op_token.type)
            right = self.parse_term()
            op_symbol = "+" if op_token.type == PLUS else "-"
            node = BinOp(node, op_symbol, right)
        return node

    def parse_term(self):

        node = self.parse_factor()
        while self.current_token().type in (STAR, SLASH):
            op_token = self.current_token()
            self.eat(op_token.type)
            right = self.parse_factor()
            op_symbol = "*" if op_token.type == STAR else "/"
            node = BinOp(node, op_symbol, right)
        return node

    def parse_factor(self):

        token = self.current_token()

        if token.type == NUMBER:
            self.eat(NUMBER)
            return Number(token.value)

        if token.type == LPAREN:
            self.eat(LPAREN)
            node = self.parse_question()
            self.eat(RPAREN)
            return node

        raise SyntaxError(f"Unexpected token: {token}")


if __name__ == "__main__":
    test_inputs = [
        "3 + 4 * 2",
        "(3 + 4) * 2",
        "6 ? 12",
        "10 - 4 / 2",
    ]

    for src in test_inputs:
        tokens = Lexer(src).tokenize()
        ast = Parser(tokens).parse()
        print(f"{src!r}  ->  {ast}")