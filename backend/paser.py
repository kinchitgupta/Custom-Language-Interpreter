from dataclasses import dataclass

from anyio.abc import ObjectStream
from git import Object

from lexer import Lexer,Token,NUMBER,PLUS,MINUS,STAR,LPAREN,RPAREN,QUESTION,EOF


@dataclass
class Number:
    value: float
    def __str__(self):
        return str(self.value)

@dataclass
class BinOp:
    left: Object
    Op: str
    right: Object

    def __str__(self):
        return f"({self.left} {self.Op} {self.right})"

class Parser:
    def __init__(self, token: list[Token]):
        self.token = token
        self.pos = 0
    def current_token(self):
        return self.token[self.pos]
    def eat(self, expected_type):
        token = self.current_token()
        if token.type != expected_type:
            raise Exception(f"Expected {expected_type} but got {token.type}")
        self.pos += 1
        return token
    def Parse(self):
        node = self.parse_question()
        if self.current_token() != EOF:
            raise Exception(f"Expected EOF but got {self.current_token()}")
        return node

    def parse_question(self):
        node = self.parse_exp():
