from tokenizer import Tokenizer, Token, TokenType
from typing import List
from dataclasses import dataclass

class Parser:

    def parse(self, tokens: List[Token]) -> None:
        token = tokens.pop(0)
        if self.match(token.type, TokenType.KEYWORD):
            self.parse_keyword(tokens)

        pass
    
    def match(self, tokenType: TokenType, *types: TokenType) -> bool:
        """Check if current token matches any of the given types"""
        if tokenType in types:
            return True
        
        raise SyntaxError(
            f"Expected {', '.join(str(t) for t in types)}, got {tokenType}"
        )
    
    def parse_keyword(self, tokens: List[Token]):
        pass

    def parse_symbol(self, tokens: List[Token]):
        pass

    def parse_operator(self, tokens: List[Token]):
        pass

    def parse_symbol(self, tokens: List[Token]):
        pass

    def sql_stmt(self, tokens: List[Token]):
        """
        sql_stmt: create_stmt | delete_stmt | drop_stmt | insert_stmt | select_stmt | update_stmt;
        """
        pass

    def create_stmt(self, tokens: List[Token]):
        """
        create_table_stmt: CREATE_ TABLE_ (IF_ NOT_ EXISTS_)? table_name;
        """
        pass

    def drop_stmt(self, tokens: List[Token]):
        """
        drop_stmt: DROP_ TABLE_ (IF_ EXISTS_)? table_name;
        """
        pass

    def select_stmt(self, tokens: List[Token]):
        """
        select_stmt: (
        SELECT_ (ALL_)? result_column (COMMA result_column)* FROM_ table_name (WHERE_ whereExpr = expr)?;
        """
        pass

    def delete_stmt(self, tokens: List[Token]):
        """        
        delete_stmt: DELETE_ FROM_ table_name (WHERE_ expr)?;
        """
        pass

    def update_stmt(self, tokens: List[Token]):
        pass
    
    def insert_stmt(self, tokens: List[Token]):
        """
        insert_stmt: INSERT_ INTO_ table_name OPEN_PAR column_name ( COMMA column_name)* CLOSE_PAR
        """
        pass

        
        
        
class ASTNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left: ASTNode = left
        self.right: ASTNode = right


@dataclass
class Keyword(ASTNode):
    val: str

@dataclass
class NumberLiteral(ASTNode):
    val: float

@dataclass
class StringLiteral(ASTNode):
    val: str

@dataclass
class Identifier(ASTNode):
    val: str

@dataclass
class Operator(ASTNode):
    val: str

@dataclass
class Symbol(ASTNode):
    val: str