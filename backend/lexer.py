from dataclasses import dataclass

NUMBER = "NUMBER"
PLUS = "PLUS"
MINUS = "MINUS"
STAR = "STAR"
SLASH = "SLASH"
LPAREN = "LPAREN"
RPAREN = "RPAREN"
QUESTION = "QUESTION"
EOF = "EOF"

@dataclass
class Token:
    type: str
    value: object = None

    def __repr__(self):
        if self.value is  not None:
            return f"{self.type}: {self.value}"
        return self.type
class Lexer:
    def __init__(self,source:str):
         self.source = source
         self.pos = 0
         self.tokens = []
    def current_token(self):
        if self.pos >= len(self.source):
            return None
        return self.source[self.pos]
    def advance(self):
        self.pos += 1

    def tokenize(self):
        while self.current_token() is not None:
            char = self.current_token()
            if char.isspace():
                self.advance()
                continue
            if char.isdigit():
                self.tokens.append(self._read_number())
                continue
            if char == '+':
                self.tokens.append(Token(PLUS))
                self.advance()
                continue
            if char == '-':
                self.tokens.append(Token(MINUS))
                self.advance()
                continue
            if char == '*':
                self.tokens.append(Token(STAR))
                self.advance()
                continue
            if char == '/':
                self.tokens.append(Token(SLASH))
                self.advance()
                continue
            if char == '(':
                self.tokens.append(Token(LPAREN))
                self.advance()
                continue
            if char == ')':
                self.tokens.append(Token(RPAREN))
                self.advance()
                continue
            if char == '?':
                self.tokens.append(Token(QUESTION))
                self.advance()
                continue
            raise Exception(f"Unexpected character '{char}'")

        self.tokens.append(Token(EOF))
        return self.tokens
    def _read_number(self):
        start = self.pos
        while self.current_token() is not None and self.current_token().isdigit():
            self.advance()
        text = self.source[start:self.pos]
        return Token(NUMBER, int(text))

if __name__ == "__main__":
    test_input = ["5+5*6?12"]
    for test in test_input:
        lexer = Lexer(test)
        token = lexer.tokenize()
        print(f"{token}")