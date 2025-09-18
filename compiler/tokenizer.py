import re
from enum import Enum
from dataclasses import dataclass
from typing import List

class TokenType(Enum):
    KEYWORD = "KEYWORD"
    IDENTIFIER = "IDENTIFIER"
    NUMBER = "NUMBER"
    STRING = "STRING"
    OPERATOR = "OPERATOR"
    SYMBOL = "SYMBOL"

@dataclass
class Token:
    type: TokenType
    value: str

class Tokenizer:
    keywords = set(["create", "drop", "table", "and", "select", "from", "where", "insert", "update", "delete"])
    operators = set(['*', '=', '>', '<'])
    symbols = set([';', ',', '(', ')'])

    @classmethod
    def tokenize(cls, sql_command: str) -> List[Token]:
        # only for single command right now, maybe later split first by ; and then split the remaining into separate statements
        # also doesnt check brackets for now
        sql_command = re.sub(r'(?<=.)[;,()]|[;,()](?=.)', ' \g<0> ', sql_command)
        words = sql_command.split()
        tokens: List[Token] = []
        for word in words:
            if word:  # Check if the word is not empty
                if word.lower() in cls.keywords:
                    tokens.append(Token(TokenType.KEYWORD, word))
                elif word in cls.operators:
                    tokens.append(Token(TokenType.OPERATOR, word))
                elif word.isdigit():
                    tokens.append(Token(TokenType.NUMBER, word))
                elif word.startswith("'") and word.endswith("'"):
                    tokens.append(Token(TokenType.STRING, word))
                elif word in cls.symbols:
                    tokens.append(Token(TokenType.SYMBOL, word))
                else:
                    tokens.append(Token(TokenType.IDENTIFIER, word))

        return tokens


tokenizer = Tokenizer()
tokens = tokenizer.tokenize("SELECT (id, name) FROM users WHERE age > 30;")
print(tokens, len(tokens))

print(f"Expected {', '.join(str(t) for t in tokens)}, got")

